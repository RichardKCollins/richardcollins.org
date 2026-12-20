#!/usr/bin/env python3
# MIT License
#
# Copyright (c) 2026 Richard Collins, The Internet Foundation
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
"""Convert a shared Google Gemini conversation (Markdown text fetch) into an
X Article draft payload (DraftJS content_state) for article_create_draft.

Python 3 standard library only. Deterministic: same input gives same output.

Usage:
  python3 gemini_to_x_article_draft.py SOURCE.txt --title "Title" \
      --url https://share.gemini.google/xxxx --out payload.json [--text out.txt]

What it repairs (all observed in Gemini share-page text fetches):
  * page chrome at the top (thumbnail, "Gemini - direct access to Google AI",
    "Created with ... Published ..."), the truncated "##### You said ..." preview
    headers, "Opens in a new window", "Source: ..." captions, standalone citation
    badges (Reddit, Wikipedia, ...) and trailing suggested-question chips;
  * sentences split across paragraphs by inline bold/links/math/citations:
    fragments are rejoined into the paragraph or list item they belong to;
  * doubled math: Gemini writes "$H_0$ H 0<ZWSP>" (LaTeX plus a rendered copy).
    The LaTeX is converted to readable Unicode (H₀, ∇ · g, 10⁻¹⁸ s⁻¹) and the
    rendered copy is dropped only after checking it matches the LaTeX;
  * flattened math in table cells ("1 0− 27" -> 10⁻²⁷, "m 3" -> m³);
  * Markdown tables -> one bullet per data row, each cell labelled in bold with
    its column header (X Article editor does not handle tables well);
  * <sup>?</sup> broken citation markers are removed.
"""
import argparse
import json
import re
import sys

ZWSP = "\u200b"
LRM = "\u200e"

# ---------------------------------------------------------------- math ----

GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
    "zeta": "ζ", "eta": "η", "theta": "θ", "iota": "ι", "kappa": "κ",
    "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
    "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ", "chi": "χ",
    "psi": "ψ", "omega": "ω", "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ",
    "Lambda": "Λ", "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ",
    "Psi": "Ψ", "Omega": "Ω",
}
SYMBOLS = {
    "nabla": "∇", "cdot": "·", "times": "×", "approx": "≈", "simeq": "≃",
    "sim": "∼", "propto": "∝", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥",
    "dots": "…", "ldots": "…", "partial": "∂", "infty": "∞", "pm": "±", "langle": "⟨", "rangle": "⟩", "times": "×", "sum": "∑", "times": "×",
}
SUB = dict(zip("0123456789+-=()aehijklmnoprstuvx",
               "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ"))
SUP = dict(zip("0123456789+-=()in", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ"))
SUP.update({"−": "⁻"})


class MathError(Exception):
    pass


def _script(arg, table, marker):
    """Render a sub/superscript: Unicode if every char maps, else marker form."""
    if arg and all(c in table for c in arg):
        return "".join(table[c] for c in arg)
    if len(arg) == 1 or (arg.startswith("(") and arg.endswith(")")):
        return marker + arg
    return marker + "(" + arg + ")"


def _tokens(src):
    out, i = [], 0
    while i < len(src):
        c = src[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", src[i:])
            if m:
                out.append(("cmd", m.group(1)))
                i += len(m.group(0))
                continue
            out.append(("chr", src[i + 1]))
            i += 2
            continue
        if c in "_^":
            out.append(("script", c))
        elif c in "{}":
            out.append((c, c))
        else:
            out.append(("chr", c))
        i += 1
    return out


class _Parser:
    def __init__(self, toks):
        self.t = toks
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def group(self):
        """Argument: a {...} group, a command, or a single character."""
        tok = self.peek()
        if tok is None:
            raise MathError("missing argument")
        if tok[0] == "{":
            self.take()
            s = self.seq(stop="}")
            if self.peek() is None or self.peek()[0] != "}":
                raise MathError("unbalanced brace")
            self.take()
            return s
        return self.atom()

    def atom(self):
        tok = self.take()
        kind, val = tok
        if kind == "cmd":
            if val in ("frac", "dfrac", "tfrac"):
                a = self.group().strip()
                b = self.group().strip()
                def wrapped(x):
                    return x.startswith("(") and x.endswith(")") and x.count("(") == 1 + x[1:-1].count("(") - 0 and _outer_parens(x)
                if (not re.fullmatch(r"[\wͰ-Ͽ⁰-₟]+", a) or re.search(r"[+\-−]", a)) and not wrapped(a):
                    a = "(" + a + ")"
                if not re.fullmatch(r"[\wͰ-Ͽ⁰-₟]+", b) and not wrapped(b):
                    b = "(" + b + ")"
                return a + "/" + b
            if val == "dot":
                return self.group().strip() + "˙"
            if val in ("left", "right"):
                nxt = self.take()
                if nxt is None:
                    return ""
                return "" if nxt[1] == "." else nxt[1]
            if val in ("det", "log", "exp", "sin", "cos"):
                return val
            if val in ("mathbf", "mathrm", "mathcal", "mathit", "boldsymbol", "text", "textrm"):
                g = self.group()
                return g if val in ("text", "textrm") else g.strip()
            if val in GREEK:
                return GREEK[val]
            if val in SYMBOLS:
                return SYMBOLS[val]
            if val in ("quad", "qquad", ",", ";", ":", " "):
                return " "
            raise MathError("unknown command \\" + val)
        if kind == "{":
            s = self.seq(stop="}")
            if self.peek() is None or self.peek()[0] != "}":
                raise MathError("unbalanced brace")
            self.take()
            return s
        if kind == "}":
            raise MathError("stray }")
        if kind == "script":
            raise MathError("stray script marker")
        return val

    def seq(self, stop=None):
        parts = []  # list of [text, had_space_before]
        while self.peek() is not None and not (stop and self.peek()[0] == stop):
            tok = self.peek()
            if tok[0] == "script":
                self.take()
                arg = self.group().strip()
                if not parts:
                    parts.append(["", False])
                if tok[1] == "_":
                    parts[-1][0] += _script(arg, SUB, "_")
                else:
                    parts[-1][0] += _script(arg, SUP, "^")
                continue
            spaced = tok[0] == "cmd" and tok[1] in SYMBOLS and tok[1] not in ("dots", "ldots")
            s = self.atom()
            if tok[1] == "partial":
                spaced = False
            if spaced:
                parts.append([s, True])
                parts.append(["", True])  # mark next as spaced
                continue
            if parts and parts[-1][0] == "" and parts[-1][1] and len(parts) > 0 and s != "":
                parts[-1] = [s, True]
                continue
            parts.append([s, False])
        text = ""
        prev_spaced = False
        for s, sp in parts:
            if s == "":
                prev_spaced = prev_spaced or sp
                continue
            if text and (sp or prev_spaced) and not text.endswith(" "):
                text += " "
            text += s
            prev_spaced = False
        return text


def _outer_parens(x):
    if not (x.startswith("(") and x.endswith(")")):
        return False
    depth = 0
    for n, ch in enumerate(x):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0 and n != len(x) - 1:
                return False
    return depth == 0


def latex_to_unicode(src):
    p = _Parser(_tokens(src))
    s = p.seq()
    if p.peek() is not None:
        raise MathError("trailing tokens in " + src)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,;.])", r"\1", s)
    s = re.sub(r"\s+_", "_", s)
    s = re.sub(r"([∑∏∫])\s+", r"\1", s)
    s = s.replace("-", "−")
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹])([A-Za-z])", r"\1 \2", s)
    s = re.sub(r"⟨\s+", "⟨", s)
    s = re.sub(r"\s+⟩", "⟩", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+\)", ")", s)
    s = s.strip()
    return s


def latex_to_flat(src):
    """Mimic the flattened rendered copy Gemini's fetch puts after $...$:
    scripts become plain characters, fractions appear denominator-first."""
    p = _FlatParser(_tokens(src))
    out = p.seq()
    if p.peek() is not None:
        raise MathError("trailing tokens in " + src)
    return out


class _FlatParser(_Parser):
    def atom(self):
        tok = self.peek()
        if tok[0] == "cmd" and tok[1] in ("frac", "dfrac", "tfrac"):
            self.take()
            a = self.group()
            b = self.group()
            return b + a
        return super().atom()

    def seq(self, stop=None):
        # Gemini's rendered copy writes a subscript before a superscript on the
        # same base (h^\mu_i renders as "h iμ"), so collect scripts per base.
        parts = []
        while self.peek() is not None and not (stop and self.peek()[0] == stop):
            tok = self.peek()
            if tok[0] == "script":
                subs, sups = [], []
                while self.peek() is not None and self.peek()[0] == "script":
                    kind = self.take()[1]
                    arg = self.group()
                    (subs if kind == "_" else sups).append(arg)
                parts.extend(subs)
                parts.extend(sups)
                continue
            parts.append(self.atom())
        return "".join(parts)


def flat_skeleton(s):
    s = s.replace(ZWSP, "").replace("−", "-")
    s = s.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789"))
    s = s.replace("⋅", "·")
    return re.sub(r"[\s_^{}\[\]|/]", "", s)


def skeleton(s):
    """Comparison form: drop spaces, ZWSP and script punctuation."""
    s = s.replace(ZWSP, "").replace("−", "-")
    return re.sub(r"[\s_^(){}]", "", s)


def _is_currency(inner, after):
    return bool(re.match(r"\d", inner)) and "\\" not in inner and bool(re.match(r"\d", after))


def dedupe_math(text, log):
    """Replace '$latex$ rendered-copy' with the Unicode rendering of latex."""
    out = []
    i = 0
    while True:
        j = text.find("$", i)
        if j < 0:
            out.append(text[i:])
            break
        k = text.find("$", j + 1)
        if k < 0:
            out.append(text[i:])
            break
        inner = text[j + 1:k]
        after = text[k + 1:]
        if "\n" in inner:
            out.append(text[i:j + 1])
            i = j + 1
            continue
        uni = latex_to_unicode(inner)
        target = flat_skeleton(latex_to_flat(inner))
        # consume the rendered duplicate that follows, if it matches
        pos = k + 1
        got = ""
        end = None
        while pos < len(text) and len(got) < len(target):
            ch = text[pos]
            if ch in " \n" + ZWSP:
                pos += 1
                continue
            got += flat_skeleton(ch)
            pos += 1
        if got == target and target:
            # trailing ZWSP belongs to the rendered copy
            while pos < len(text) and text[pos] == ZWSP:
                pos += 1
            end = pos
        elif target == "":
            end = k + 1
        if end is None and _is_currency(inner, after.lstrip()):
            # e.g. "$1B–$5B": dollar amounts, not math
            out.append(text[i:j + 1])
            i = j + 1
            continue
        if end is None:
            log.setdefault("math_without_duplicate", []).append(inner)
            end = k + 1
        out.append(text[i:j])
        lead = ""
        if out and out[-1] and not out[-1][-1].isspace() and out[-1][-1] not in "([{\"'“‘—-":
            lead = " "
        trail = ""
        if end < len(text) and (text[end].isalnum() or "Ͱ" <= text[end] <= "Ͽ"):
            trail = " "
        out.append(lead + uni + trail)
        log["math_spans"] = log.get("math_spans", 0) + 1
        i = end
    return "".join(out)


SUPD = dict(zip("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
SUBD = dict(zip("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def fix_flat_math(s):
    """Repair math that the fetch flattened into spaced plain text (tables)."""
    s = s.replace(ZWSP, "\u0001")  # ZWSP marks the end of a sub/superscript
    # scientific notation: "1 0− 27" / "1 0 20"  -> 10⁻²⁷ / 10²⁰
    s = re.sub(r"\b1 0(− ?| )(\d+)\b",
               lambda m: "10" + ("⁻" if "−" in m.group(1) else "")
               + "".join(SUPD[c] for c in m.group(2)), s)
    # unit exponents: "m 3", "s− 1", "yr− 1", "cm 3"
    s = re.sub(r"\b(m|s|yr|cm)(− ?)(\d)\b", lambda m: m.group(1) + SUPD["-"] + SUPD[m.group(3)], s)
    s = re.sub(r"\b(m|s|yr|cm) (\d)\b", lambda m: m.group(1) + SUPD[m.group(2)], s)
    # subscripts: "H 0<ZW>", "ρΛ<ZW>", "aΛ<ZW>", "z˙"
    s = re.sub(r"\bH 0\u0001", "H₀", s)
    s = s.replace("ρΛ\u0001", "ρ" + SUB.get("Λ", "_Λ"))
    s = s.replace("aΛ\u0001", "a_Λ")
    s = s.replace("z˙", "ż")
    # fraction "3 1<ZW>" meaning 1/3
    s = s.replace("3 1\u0001", "(1/3)")
    s = re.sub(r"\(1/3\)(?=\S)", "(1/3) ", s)
    # superscripts written as "c 2" right after a symbol, e.g. "Λ c 2 r"
    s = re.sub(r"\b([A-Za-zα-ωΑ-Ω]) (\d)\b(?!\d)", lambda m: m.group(1) + SUPD[m.group(2)], s)
    s = re.sub(r"(\d)– (\d)", r"\1–\2", s)
    s = s.replace("\u0001", "")
    s = s.replace("∇⋅", "∇·").replace("⋅", "·")
    s = s.replace("∇·", "∇ · ")
    s = re.sub(r"−\s+(?=\d)", "−", s)
    s = re.sub(r"(?<=[\wͰ-Ͽ₀-₟⁰-₞²³])\+(?=[\wͰ-Ͽ])", " + ", s)
    s = re.sub(r"\s*=\s*", " = ", s)
    s = re.sub(r"\s*∝\s*", " ∝ ", s)
    s = re.sub(r" {2,}", " ", s)
    return s


# ------------------------------------------------------------- parsing ----

CITATION_BADGES = {"Reddit", "SciTechDaily", "arXiv", "CosmoSim", "Wikipedia",
                   "ResearchGate", "NASA", "CO Meeting Organizer"}


def parse_turns(raw, log):
    lines = raw.replace("\r\n", "\n").split("\n")
    starts = [i for i, l in enumerate(lines) if l.startswith("##### You said")]
    if not starts:
        raise SystemExit("no '##### You said' turn headers found")
    turns = []
    for n, s in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        body = lines[s + 1:end]
        # user message = first non-blank paragraph after the preview header
        k = 0
        while k < len(body) and not body[k].strip():
            k += 1
        user = []
        while k < len(body) and body[k].strip():
            user.append(body[k].strip())
            k += 1
        turns.append({"user": " ".join(user), "reply_lines": body[k:]})
    return turns


CITMARK = "\u0002CITATION\u0002"


def classify_noise(lines, log):
    """Return content lines with UI noise removed / replaced by notes.

    Citation badges become a CITMARK line so the paragraph join step can see
    that the paragraph before the badge was split off by an inline citation.
    """
    out = []
    i = 0
    n = len(lines)
    while i < n:
        l = lines[i]
        t = l.strip()
        if t in CITATION_BADGES:
            log.setdefault("citation_badges_removed", []).append(t)
            out.append(CITMARK)
            i += 1
            continue
        if t.startswith("Opens in a new window"):
            # image block: the "Opens in a new window" line, then up to two
            # caption lines ("Source: ..." and the caption ending in "Source: ...")
            block = [t]
            j = i + 1
            captions = 0
            while j < n and captions < 2:
                if not lines[j].strip():
                    j += 1
                    continue
                if "Source:" in lines[j] or captions == 0 and lines[j].strip().startswith("Source:"):
                    block.append(lines[j].strip())
                    captions += 1
                    j += 1
                    if "Source:" in block[-1] and not block[-1].startswith("Source:"):
                        break
                    continue
                break
            log.setdefault("image_blocks_omitted", []).append(" / ".join(block))
            out.append("")
            if any("Structure of the Milky Way Galaxy" in b for b in block):
                out.append("[Diagram in the Gemini conversation: Structure of the Milky Way Galaxy. Not included here.]")
            elif any("LISA" in b for b in block):
                out.append("[Image in the Gemini conversation: The heliocentric orbit of the LISA constellation (Heliocentric 1 AU triangular detector geometry, source: ResearchGate). Not included here.]")
            else:
                out.append("[Image in the Gemini conversation. Not included here.]")
            out.append("")
            i = j
            continue
        if t.startswith("Source: Made with Google AI"):
            i += 1
            continue
        if t.startswith("If you want to ") and t.endswith(":"):
            # trailing suggested follow-up chips: this line and the short chip lines after it
            chips = [t]
            j = i + 1
            while j < n:
                if not lines[j].strip():
                    j += 1
                    continue
                if lines[j].startswith(" ") and not lines[j].strip().startswith("If you want"):
                    chips.append(lines[j].strip())
                    j += 1
                    continue
                break
            rest = [x for x in lines[j:] if x.strip()]
            if not rest:
                log.setdefault("suggestion_chips_removed", []).append(chips)
                break
        out.append(l)
        i += 1
    return out


def _kind_of(line):
    t = line.strip()
    if t == CITMARK:
        return "cit", t
    if t.startswith("[Diagram") or t.startswith("[Image"):
        return "note", t
    if t.startswith("|"):
        return "table", t
    if t.startswith("#"):
        return "heading", t
    m = re.match(r"^(- |\* )(.*)", t)
    if m:
        return "ul", m.group(2)
    m = re.match(r"^(\d+)\. (.*)", t)
    if m:
        return "ol", m.group(2)
    return "p", t


def _is_display_equation(t):
    """A paragraph that is only a formula (has '=' or '≃', no sentence words)."""
    if not re.search(r"[=≃≈]", t) or re.search(r"[.!?:]$", t):
        return False
    t2 = re.sub(r"\\[A-Za-z]+", " ", t.replace("$", " "))
    words = [w for w in re.findall(r"[A-Za-z]{3,}", t2) if w not in ("det", "const")]
    return not words


def join_with_flags(lines):
    """One unit per non-blank line (the fetch puts every paragraph, list item
    and table row on its own line), then rejoin fragments of split sentences."""
    units = []
    pending_blanks = True
    raw_units = []
    for l in lines:
        if not l.strip():
            pending_blanks = True
            continue
        kind, t = _kind_of(l)
        raw_units.append({"kind": kind, "text": t, "lead": l.startswith(" "),
                          "after_blank": pending_blanks})
        pending_blanks = False
    # citation flags: a unit followed (after blanks) by a citation marker
    for n, u in enumerate(raw_units):
        u["cit"] = n + 1 < len(raw_units) and raw_units[n + 1]["kind"] == "cit"
    raw_units = [u for u in raw_units if u["kind"] != "cit"]

    merged = []
    for u in raw_units:
        prev = merged[-1] if merged else None
        if prev and u["kind"] == "p" and prev["kind"] in ("p", "ul", "ol"):
            t, pt = u["text"], prev["text"]
            ends_sentence = bool(re.search(r"[.!?:;)\"”]$", pt))
            cont = False
            if u["lead"] or t[0] in ",;—)":
                cont = True
            elif not ends_sentence:
                cont = True
            elif prev["kind"] in ("ul", "ol") and u["cit"]:
                cont = True
            elif prev["kind"] in ("ul", "ol") and pt.endswith(":"):
                cont = True
            elif pt.endswith(";"):
                cont = True
            if cont and prev["kind"] == "p" and not u["lead"] and t[0] not in ",;—)" \
                    and _is_display_equation(pt) and (t[0].isupper() or t[0] in "([\"'“"):
                # a standalone display equation followed by a new sentence
                cont = False
            if cont:
                if pt.endswith(("(", "—", "–")) or t.startswith((",", ")", ".", ";")):
                    prev["text"] = pt + t
                elif pt.endswith("—") :
                    prev["text"] = pt + t
                else:
                    prev["text"] = pt + " " + t
                prev["merged"] = prev.get("merged", 0) + 1
                prev["cit"] = u["cit"]
                continue
        merged.append(dict(u))
    # tidy spacing around dashes and opening parentheses
    for u in merged:
        u["text"] = re.sub(r"(?<=\w) +—(?=\w)", "—", u["text"])
        u["text"] = re.sub(r"(?<=[₀-₟⁰-₞²³¹]) +(?=-)", "", u["text"])
    return merged


def split_table_row(row):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


# ------------------------------------------------------- inline markup ----

def parse_inline(text):
    """Return (plain_text, style_ranges). Handles **bold**, *italic*, [t](url)."""
    out = []
    styles = []
    links = []
    i = 0
    buf = ""

    def flush():
        nonlocal buf
        if buf:
            out.append(buf)
            buf = ""

    def pos():
        return sum(len(x) for x in out) + len(buf)

    pattern = re.compile(r"\*\*(.+?)\*\*|\*(?!\s)(.+?)(?<!\s)\*|\[([^\]]+)\]\((https?://[^)\s]+)\)")
    while True:
        m = pattern.search(text, i)
        if not m:
            buf += text[i:]
            break
        buf += text[i:m.start()]
        if m.group(1) is not None:
            flush()
            start = pos()
            inner, st, lk = parse_inline(m.group(1))
            out.append(inner)
            styles.append((start, len(inner), "bold"))
            styles.extend((start + a, b, c) for a, b, c in st)
            links.extend((start + a, b, c) for a, b, c in lk)
        elif m.group(2) is not None:
            flush()
            start = pos()
            inner, st, lk = parse_inline(m.group(2))
            out.append(inner)
            styles.append((start, len(inner), "italic"))
            styles.extend((start + a, b, c) for a, b, c in st)
            links.extend((start + a, b, c) for a, b, c in lk)
        else:
            flush()
            start = pos()
            out.append(m.group(3))
            links.append((start, len(m.group(3)), m.group(4)))
        i = m.end()
    flush()
    return "".join(out), styles, links


def u16(s):
    return len(s.encode("utf-16-le")) // 2


def u16off(s, idx):
    return u16(s[:idx])


class Builder:
    def __init__(self):
        self.blocks = []
        self.entities = []

    def add(self, kind, text, prefix_bold=None, extra_links=None):
        plain, styles, links = parse_inline(text)
        if prefix_bold:
            plain = prefix_bold + plain
            styles = [(a + len(prefix_bold), b, c) for a, b, c in styles]
            links = [(a + len(prefix_bold), b, c) for a, b, c in links]
            styles.append((0, len(prefix_bold.rstrip()), "bold"))
        if extra_links:
            for a, b, url in extra_links:
                links.append((a, b, url))
        blk = {"text": plain, "type": kind,
               "inline_style_ranges": [
                   {"offset": u16off(plain, a), "length": u16off(plain, a + b) - u16off(plain, a), "style": c}
                   for a, b, c in styles if b > 0],
               "entity_ranges": []}
        for a, b, url in links:
            key = len(self.entities)
            self.entities.append({"key": str(key), "value": {
                "type": "link", "mutability": "mutable", "data": {"url": url}}})
            blk["entity_ranges"].append({
                "offset": u16off(plain, a), "length": u16off(plain, a + b) - u16off(plain, a), "key": key})
        self.blocks.append(blk)


def convert(raw, title, url, user_label="Richard wrote to Gemini: ",
            gemini_label="Gemini produced: "):
    log = {}
    turns = parse_turns(raw, log)
    b = Builder()
    stats = {"user_turns": 0, "gemini_turns": 0, "tables_converted": 0,
             "table_rows_as_bullets": 0, "fragments_rejoined": 0}
    for n, turn in enumerate(turns, 1):
        # user message
        um = turn["user"].replace(LRM, "")
        um = dedupe_math(um, log)
        b.add("unstyled", um, prefix_bold=user_label)
        stats["user_turns"] += 1
        lines = classify_noise(turn["reply_lines"], log)
        # mark paragraphs followed by a citation badge
        units = join_with_flags(lines)
        stats["fragments_rejoined"] += sum(u.get("merged", 0) for u in units)
        first = True
        ti = 0
        while ti < len(units):
            u = units[ti]
            if u["kind"] == "table":
                rows = []
                while ti < len(units) and units[ti]["kind"] == "table":
                    rows.append(units[ti]["text"])
                    ti += 1
                header = split_table_row(rows[0])
                data = [split_table_row(r) for r in rows[1:]
                        if not re.fullmatch(r"\|?[\s:|-]+\|?", r.strip())]
                stats["tables_converted"] += 1
                for r in data:
                    parts = []
                    for h, c in zip(header, r):
                        h2 = fix_flat_math(dedupe_math(h, log))
                        c2 = fix_flat_math(dedupe_math(c, log))
                        parts.append("**" + h2 + ":** " + c2)
                    b.add("unordered-list-item", "; ".join(parts))
                    stats["table_rows_as_bullets"] += 1
                if first:
                    stats["gemini_turns"] += 1
                    first = False
                continue
            text = dedupe_math(u["text"], log).replace("<sup>?</sup>", "")
            text = text.replace(ZWSP, "").replace(LRM, "")
            text = re.sub(r"\s+", " ", text).strip()
            kind = {"heading": None, "ul": "unordered-list-item", "ol": "ordered-list-item",
                    "p": "unstyled", "note": "unstyled"}[u["kind"]]
            if u["kind"] == "heading":
                level = len(re.match(r"#+", text).group(0))
                text = text[level:].strip()
                kind = "header-two" if level >= 4 else "header-one"
            if first:
                b.add(kind, text, prefix_bold=gemini_label)
                stats["gemini_turns"] += 1
                first = False
            else:
                b.add(kind, text)
            ti += 1
    if url:
        label = "Original conversation with Google Gemini: "
        b.add("unstyled", label + url, extra_links=[(len(label), len(url), url)])
    return {"content_state": {"blocks": b.blocks, "entities": b.entities},
            "stats": stats, "log": log, "turns": turns}


def validate(payload, expect_turns=None):
    cs = payload["content_state"]
    errs = []
    keys = {e["key"] for e in cs["entities"]}
    for i, blk in enumerate(cs["blocks"]):
        L = u16(blk["text"])
        for r in blk.get("inline_style_ranges", []) + blk.get("entity_ranges", []):
            if not (r["offset"] >= 0 and r["length"] > 0 and r["offset"] + r["length"] <= L):
                errs.append(f"block {i}: bad range {r}")
        for r in blk.get("entity_ranges", []):
            if str(r["key"]) not in keys:
                errs.append(f"block {i}: missing entity {r['key']}")
        t = blk["text"]
        if re.search(r"\|\s*:?-{2,}", t) or t.startswith("|"):
            errs.append(f"block {i}: raw table row")
        for bad in ("##### You said", "Opens in a new window", "$", ZWSP, "<sup>", "Made with Google AI"):
            if bad in t and not (bad == "$" and re.search(r"\$\d", t)):
                errs.append(f"block {i}: leftover artifact {bad!r}")
    if expect_turns:
        nu = sum(1 for b in cs["blocks"] if b["text"].startswith("Richard wrote to Gemini:"))
        ng = sum(1 for b in cs["blocks"] if b["text"].startswith("Gemini produced:"))
        if nu != expect_turns or ng != expect_turns:
            errs.append(f"turn counts {nu}/{ng}, expected {expect_turns}")
    return errs


def plain_text(payload):
    out = []
    for b in payload["content_state"]["blocks"]:
        pre = {"unordered-list-item": "- ", "ordered-list-item": "1. ",
               "header-one": "## ", "header-two": "### ", "blockquote": "> "}.get(b["type"], "")
        out.append(pre + b["text"])
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("source")
    ap.add_argument("--title", required=True)
    ap.add_argument("--url", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--text", default="")
    ap.add_argument("--expect-turns", type=int, default=0)
    a = ap.parse_args()
    raw = open(a.source, encoding="utf-8").read()
    res = convert(raw, a.title, a.url)
    payload = {"title": a.title, "content_state": res["content_state"]}
    errs = validate(payload, a.expect_turns or None)
    json.dump(payload, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if a.text:
        open(a.text, "w", encoding="utf-8").write(plain_text(payload))
    blocks = res["content_state"]["blocks"]
    from collections import Counter
    c = Counter(b["type"] for b in blocks)
    words = sum(len(b["text"].split()) for b in blocks)
    report = dict(res["stats"])
    report.update({"blocks": len(blocks), "block_types": dict(c),
                   "links": len(res["content_state"]["entities"]), "words": words,
                   "math_spans": res["log"].get("math_spans", 0),
                   "math_without_duplicate": res["log"].get("math_without_duplicate", []),
                   "citation_badges_removed": res["log"].get("citation_badges_removed", []),
                   "image_blocks_omitted": res["log"].get("image_blocks_omitted", []),
                   "suggestion_chips_removed": res["log"].get("suggestion_chips_removed", []),
                   "validation_errors": errs})
    print(json.dumps(report, ensure_ascii=False, indent=1))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
