#!/usr/bin/env python3
# gc.py  (grok-library.py)  MIT license
# Written by Grok Bot for Richard Collins, The Internet Foundation, 2026-12-30.
#
# Builds a private, searchable library of your Grok conversations on X from the
# file data/grok-chat-item.js in an unzipped X archive. Runs on your own computer.
# Uses only the Python 3 standard library (Python 3.8 or newer). Uses no network.
# Never changes any file of the archive.
#
# Build, inside the unzipped archive folder (the folder that contains "data"):
#     python3 gc.py
#   Creates one folder there:  grok-library-through-YYYY-MM-DD
#   (YYYY-MM-DD is the date, UTC, of the latest Grok message.)
#   The terminal shows only that folder name.
#
# Search the library afterwards, from the same folder:
#     python3 gc.py gravity waves
#   Writes the results to a dated file inside the library folder and shows only
#   that file name. All words must appear in a message (any order, any case).
#   Put quotes around a phrase:  python3 gc.py "gravity waves"
#
# If something goes wrong, a dated error file is written in the current folder
# and the terminal shows only its name.
import datetime
import glob
import hashlib
import html
import json
import os
import re
import shutil
import sqlite3
import sys
import time
import traceback
import unicodedata
#
# MIT License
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

VERSION = '1.0'
PROGRAM = 'gc.py'
LIB_PREFIX = 'grok-library-through-'
MARKER = 'grok-library-info.json'
MAX_RESULTS = 500
SHARD_CHARS = 1500000

T0 = time.time()


class LibraryError(Exception):
    pass


# ---------------------------------------------------------------- time zones

def _nth_sunday(year, month, n):
    d = datetime.date(year, month, 1)
    first = 1 + (6 - d.weekday()) % 7
    return first + 7 * (n - 1)


def _last_sunday(year, month):
    if month == 12:
        nxt = datetime.date(year + 1, 1, 1)
    else:
        nxt = datetime.date(year, month + 1, 1)
    d = nxt - datetime.timedelta(days=1)
    return d.day - (d.weekday() - 6) % 7


def chicago_offset_hours(u):
    """Hours from UTC for America/Chicago at naive UTC datetime u (US rules)."""
    y = u.year
    if y >= 2007:
        start = datetime.datetime(y, 3, _nth_sunday(y, 3, 2), 8)   # 02:00 CST
        end = datetime.datetime(y, 11, _nth_sunday(y, 11, 1), 7)   # 02:00 CDT
    elif y >= 1967:
        start = datetime.datetime(y, 4, _nth_sunday(y, 4, 1), 8)
        end = datetime.datetime(y, 10, _last_sunday(y, 10), 7)
    else:
        return -6
    return -5 if start <= u < end else -6


def chicago_abbrev(off):
    return 'CDT' if off == -5 else 'CST'


def parse_time(v):
    """Return (naive UTC datetime or None, original string)."""
    if v in (None, ''):
        return None, ''
    s = str(v).strip()
    try:
        if isinstance(v, (int, float)) or s.isdigit():
            n = float(s)
            if n > 1e11:
                n /= 1000.0
            return datetime.datetime.utcfromtimestamp(n), s
        m = re.match(r'^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2})(?:\.(\d+))?)?\s*(Z|[+-]\d{2}:?\d{2})?$', s)
        if m:
            y, mo, d, h, mi = (int(m.group(i)) for i in range(1, 6))
            se = int(m.group(6) or 0)
            frac = m.group(7) or ''
            us = int((frac + '000000')[:6]) if frac else 0
            dt = datetime.datetime(y, mo, d, h, mi, se, us)
            tz = m.group(8)
            if tz and tz != 'Z':
                sign = 1 if tz[0] == '+' else -1
                tzs = tz[1:].replace(':', '')
                dt -= sign * datetime.timedelta(hours=int(tzs[:2]), minutes=int(tzs[2:]))
            return dt, s
        dt = datetime.datetime.strptime(s, '%a %b %d %H:%M:%S %z %Y')
        return (dt - dt.utcoffset()).replace(tzinfo=None), s
    except Exception:
        return None, s


def fmt_utc(dt):
    return dt.strftime('%Y-%m-%d %H:%M:%S') if dt else ''


def chicago_parts(dt):
    if not dt:
        return '', ''
    off = chicago_offset_hours(dt)
    return (dt + datetime.timedelta(hours=off)).strftime('%Y-%m-%d %H:%M:%S'), chicago_abbrev(off)


def fmt_chicago(dt):
    c, ab = chicago_parts(dt)
    return (c + ' ' + ab) if c else ''


# ---------------------------------------------------------------- loading

def find_sources():
    """Return list of (path, kind). kind 'whole' files parse alone; 'piece' files are joined."""
    whole = []
    for p in [os.path.join('data', 'grok-chat-item.js')]:
        if os.path.isfile(p):
            whole.append(p)
    parts = sorted(glob.glob(os.path.join('data', 'grok-chat-item-part*.js')))
    if whole:
        return [(p, 'whole') for p in whole]
    if parts:
        return [(p, 'whole') for p in parts]
    pieces = sorted(glob.glob('grok-chats-*-part-*')) + sorted(glob.glob(os.path.join('data', 'grok-chats-*-part-*')))
    pieces += sorted(glob.glob('grok-chat-item-part-*'))
    if pieces:
        return [(p, 'piece') for p in pieces]
    return []


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def parse_body(s, path):
    s = s.lstrip('\ufeff')
    stripped = s.lstrip()
    if stripped.startswith('[') or stripped.startswith('{'):
        body = stripped.strip().rstrip(';')
    else:
        i = s.find('=')
        if i < 0:
            raise LibraryError('No JSON found in ' + path)
        body = s[i + 1:].strip().rstrip(';')
    if not body:
        return []
    d = json.loads(body)
    return d if isinstance(d, list) else [d]


def inner(r):
    if isinstance(r, dict) and len(r) == 1:
        v = next(iter(r.values()))
        if isinstance(v, dict):
            return v
    return r if isinstance(r, dict) else {}


def load_sources():
    srcs = find_sources()
    if not srcs:
        raise LibraryError('Could not find data/grok-chat-item.js (or its -part files) in this folder. '
                           'Run this program inside the unzipped X archive folder, the one that contains the "data" folder.')
    info = []
    records = []  # (source path, index in that source, raw record)
    if srcs[0][1] == 'piece':
        text = ''
        for p, _ in srcs:
            with open(p, encoding='utf-8') as f:
                text += f.read()
            info.append({'path': p, 'bytes': os.path.getsize(p), 'sha256': sha256_file(p)})
        recs = parse_body(text, srcs[0][0])
        for i, r in enumerate(recs):
            records.append((srcs[0][0] + ' (joined pieces)', i, r))
    else:
        for p, _ in srcs:
            with open(p, encoding='utf-8') as f:
                text = f.read()
            info.append({'path': p, 'bytes': os.path.getsize(p), 'sha256': sha256_file(p)})
            for i, r in enumerate(parse_body(text, p)):
                records.append((p, i, r))
    return info, records


# ---------------------------------------------------------------- helpers

def label(v):
    if isinstance(v, dict):
        for k in ('name', 'originalName'):
            if v.get(k) not in (None, ''):
                return str(v[k])
        if v.get('value') not in (None, ''):
            return str(v['value'])
        return ''
    return '' if v is None else str(v)


def as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        return v
    return [v]


def clean_ws(s):
    return re.sub(r'\s+', ' ', s).strip()


def slugify(s, n=40):
    s = unicodedata.normalize('NFC', s).lower()
    s = ''.join(ch if ((ch.isascii() and ch.isalnum()) or (not ch.isascii() and unicodedata.category(ch)[0] in 'LMN')) else '-' for ch in s)
    s = re.sub(r'-+', '-', s).strip('-')
    if len(s) > n:
        s = s[:n].rsplit('-', 1)[0] if '-' in s[:n] else s[:n]
    return s.strip('-') or 'conversation'


def tsv_cell(v):
    s = '' if v is None else str(v)
    return s.replace('\t', ' ').replace('\r', ' ').replace('\n', ' ')


def js_json(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    return s.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026') \
            .replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')


def provisional_name(msgs):
    """Opening words of the first user message that has text; derived, not a Grok title."""
    pick = None
    basis = ''
    for m in msgs:
        if m['sender'].lower() == 'user' and clean_ws(m['text']):
            pick, basis = m, 'first message you wrote that has text'
            break
    if pick is None:
        for m in msgs:
            if clean_ws(m['text']):
                pick, basis = m, 'first message with text (no user text)'
                break
    if pick is None:
        return '(no text in this conversation)', 'no text'
    words = clean_ws(pick['text']).split(' ')
    name = ' '.join(words[:12])
    if len(name) > 100:
        name = name[:100].rstrip()
    if len(words) > 12 or len(clean_ws(pick['text'])) > len(name):
        name += ' ...'
    return name, basis


# ---------------------------------------------------------------- media

def index_media():
    folder = None
    for cand in (os.path.join('data', 'grok_chat_media'), os.path.join('data', 'grok-chat-media')):
        if os.path.isdir(cand):
            folder = cand
            break
    files = []
    if folder:
        for root, dirs, names in os.walk(folder):
            dirs.sort()
            for n in sorted(names):
                p = os.path.join(root, n)
                files.append({'path': p, 'name': n, 'bytes': os.path.getsize(p)})
    return folder, files


def match_media(files, media_ids, chat_ids):
    """Match media file names to attachment mediaId, else to chatId (README says the numeric part
    of the file name corresponds to a message; the archive has no message id, so both are tried)."""
    by_media = {}
    for f in files:
        nums = re.findall(r'\d{6,}', f['name'])
        f['numbers'] = nums
        f['match'] = ''
        f['match_kind'] = ''
    for f in files:
        for n in f['numbers']:
            if n in media_ids:
                f['match'], f['match_kind'] = n, 'attachment mediaId'
                break
        if not f['match']:
            for n in f['numbers']:
                if n in chat_ids:
                    f['match'], f['match_kind'] = n, 'chatId'
                    break
    return files


# ---------------------------------------------------------------- build model

def build_model():
    src_info, records = load_sources()
    msgs = []
    for order, (path, idx, raw) in enumerate(records):
        g = inner(raw)
        dt, orig = parse_time(g.get('createdAt'))
        text = g.get('message')
        if text is None:
            text = ''
        elif not isinstance(text, str):
            text = json.dumps(text, ensure_ascii=False)
        sender = label(g.get('sender'))
        atts = []
        for a in as_list(g.get('attachments')):
            if isinstance(a, dict):
                atts.append({k: ('' if a.get(k) is None else str(a.get(k))) for k in ('fileName', 'mediaId', 'mimeType', 'url')})
            else:
                atts.append({'fileName': str(a), 'mediaId': '', 'mimeType': '', 'url': ''})
        posts = [str(p) for p in as_list(g.get('postIds')) if p not in (None, '')]
        chat = g.get('chatId')
        chat = '' if chat is None else str(chat)
        msgs.append({
            'order': order, 'source': path, 'index': idx, 'raw': raw,
            'chat': chat or '(no chat id)', 'dt': dt, 'created_raw': orig,
            'text': text, 'sender': sender or '(unknown)',
            'mode': label(g.get('grokMode')),
            'account': '' if g.get('accountId') is None else str(g.get('accountId')),
            'posts': posts, 'atts': atts,
        })
    if not msgs:
        raise LibraryError('The Grok chat file was read, but it contains no messages.')

    def sender_rank(s):
        s = s.lower()
        return 0 if s == 'user' else (1 if s in ('agent', 'grok') else 2)

    far = datetime.datetime.max
    msgs.sort(key=lambda m: (m['dt'] is None, m['dt'] or far, sender_rank(m['sender']), m['order']))

    chats = {}
    for m in msgs:
        chats.setdefault(m['chat'], []).append(m)

    convs = []
    for cid, ms in chats.items():
        for seq, m in enumerate(ms, 1):
            m['seq'] = seq
        dated = [m['dt'] for m in ms if m['dt']]
        start = min(dated) if dated else None
        end = max(dated) if dated else None
        name, basis = provisional_name(ms)
        posts = []
        for m in ms:
            for p in m['posts']:
                if p not in posts:
                    posts.append(p)
        convs.append({
            'chat': cid, 'msgs': ms, 'start': start, 'end': end, 'name': name, 'basis': basis,
            'posts': posts,
            'n': len(ms),
            'n_user': sum(1 for m in ms if m['sender'].lower() == 'user'),
            'n_grok': sum(1 for m in ms if m['sender'].lower() in ('agent', 'grok')),
            'chars': sum(len(m['text']) for m in ms),
            'empty': sum(1 for m in ms if m['text'] == ''),
            'atts': sum(len(m['atts']) for m in ms),
        })
    convs.sort(key=lambda c: (c['start'] is None, c['start'] or far, c['chat']))

    used = set()
    for c in convs:
        if c['start']:
            folder = c['start'].strftime('%Y/%m')
            stamp = c['start'].strftime('%Y-%m-%d-%H%M%S')
        else:
            folder, stamp = 'undated', 'undated'
        base = stamp + '-' + slugify(c['name'] if not c['name'].startswith('(') else '')
        rel = 'conversations/' + folder + '/' + base
        if rel in used:
            rel += '-' + (re.sub(r'\W', '', c['chat'])[-6:] or 'x')
        k = 2
        while rel in used:
            rel = rel + '-' + str(k)
            k += 1
        used.add(rel)
        c['md'] = rel + '.md'
        c['html'] = rel + '.html'
        c['folder'] = folder
    for i, c in enumerate(convs):
        c['i'] = i
    return src_info, msgs, convs


# ---------------------------------------------------------------- writers

CSS = """
body{font-family:Georgia,'Liberation Serif',serif;font-size:19px;line-height:1.5;color:#000;background:#fff;margin:0;padding:0 24px 40px 24px;max-width:1500px}
h1{font-size:30px;margin:18px 0 8px 0} h2{font-size:24px;margin:22px 0 6px 0}
a{color:#003399;text-decoration:underline} a:visited{color:#551a8b}
.note{border:2px solid #000;padding:8px 12px;margin:10px 0;background:#fff8d6;color:#000}
.meta{color:#000}
table{border-collapse:collapse;width:100%;margin-top:10px}
th,td{border:1px solid #000;padding:6px 8px;vertical-align:top;text-align:left;color:#000}
th{background:#dde6f5;cursor:pointer;font-size:18px}
th button{font:inherit;font-weight:bold;background:none;border:none;cursor:pointer;color:#000;padding:0;text-align:left}
tr:nth-child(even) td{background:#f2f2f2}
input,select{font-size:19px;padding:4px;color:#000;background:#fff;border:2px solid #000}
label{font-weight:bold;color:#000}
.msg{border:2px solid #000;margin:14px 0;padding:8px 14px;background:#fff}
.msg.user{border-left:10px solid #003399}
.msg.grok{border-left:10px solid #7a4b00}
.who{font-weight:bold;font-size:20px}
pre.txt{white-space:pre-wrap;word-wrap:break-word;font-family:inherit;font-size:19px;margin:6px 0;color:#000}
.small{font-size:17px;color:#000}
nav{margin:8px 0}
"""


def page(title, body, depth=0):
    up = '../' * depth
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>' + html.escape(title) + '</title>\n<style>' + CSS + '</style></head>\n<body>\n'
            + body + '\n</body></html>\n'), up


def post_url(pid):
    return 'https://x.com/i/status/' + pid


def write_conversation_files(root, c, media_by_id, prev, nxt):
    ms = c['msgs']
    # Markdown / plain text
    L = []
    L.append('# ' + c['name'])
    L.append('')
    L.append('Provisional name, derived from the opening words of the ' + c['basis'] + '. Not a title given by Grok; the X archive has no titles.')
    L.append('')
    L.append('- Chat id: ' + c['chat'])
    L.append('- Start: ' + (fmt_utc(c['start']) + ' UTC, ' + fmt_chicago(c['start']) + ' America/Chicago' if c['start'] else 'unknown'))
    L.append('- End: ' + (fmt_utc(c['end']) + ' UTC, ' + fmt_chicago(c['end']) + ' America/Chicago' if c['end'] else 'unknown'))
    L.append('- Messages: %d (user %d, Grok %d); characters: %d' % (c['n'], c['n_user'], c['n_grok'], c['chars']))
    if c['posts']:
        L.append('- Referenced X posts: ' + ' '.join(post_url(p) for p in c['posts']))
    L.append('')
    for m in ms:
        who = 'You' if m['sender'].lower() == 'user' else ('Grok' if m['sender'].lower() in ('agent', 'grok') else m['sender'])
        L.append('-' * 72)
        L.append('[%d] %s | %s UTC | %s%s' % (m['seq'], who, fmt_utc(m['dt']) or m['created_raw'] or 'unknown time',
                                             fmt_chicago(m['dt']), (' | mode ' + m['mode']) if m['mode'] else ''))
        if m['posts']:
            L.append('Referenced X posts: ' + ' '.join(post_url(p) for p in m['posts']))
        for a in m['atts']:
            L.append('Attachment: ' + ' | '.join(x for x in (a['fileName'], a['mimeType'], a['mediaId'], a['url']) if x))
            for f in media_by_id.get(a['mediaId'], []):
                L.append('Media file in archive: ' + f['path'])
        L.append('')
        L.append(m['text'] if m['text'] != '' else '(empty message)')
        L.append('')
    md_path = os.path.join(root, c['md'])
    os.makedirs(os.path.dirname(md_path), exist_ok=True)
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')

    # HTML
    depth = c['html'].count('/')
    up = '../' * depth
    e = html.escape
    B = []
    B.append('<nav><a href="' + up + 'index.html">Back to the list of conversations</a>')
    if prev:
        B.append(' | <a href="' + up + prev['html'] + '">Previous conversation</a>')
    if nxt:
        B.append(' | <a href="' + up + nxt['html'] + '">Next conversation</a>')
    B.append(' | <a href="' + e(os.path.basename(c['md'])) + '">Plain text copy (.md)</a></nav>')
    B.append('<h1>' + e(c['name']) + '</h1>')
    B.append('<p class="note">Provisional name, derived from the opening words of the ' + e(c['basis']) +
             '. Not a title given by Grok; the X archive has no titles.</p>')
    B.append('<p class="meta">Chat id: ' + e(c['chat']) + '<br>Start: ' + e(fmt_utc(c['start'])) + ' UTC, ' + e(fmt_chicago(c['start'])) +
             ' America/Chicago<br>End: ' + e(fmt_utc(c['end'])) + ' UTC, ' + e(fmt_chicago(c['end'])) + ' America/Chicago<br>'
             'Messages: %d (you %d, Grok %d); characters: %d</p>' % (c['n'], c['n_user'], c['n_grok'], c['chars']))
    if c['posts']:
        B.append('<p>Referenced X posts: ' + ' '.join('<a href="' + e(post_url(p)) + '">' + e(p) + '</a>' for p in c['posts']) + '</p>')
    for m in ms:
        is_user = m['sender'].lower() == 'user'
        who = 'You' if is_user else ('Grok' if m['sender'].lower() in ('agent', 'grok') else m['sender'])
        B.append('<div class="msg ' + ('user' if is_user else 'grok') + '">')
        B.append('<div class="who">[%d] %s <span class="small">%s UTC | %s%s</span></div>' % (
            m['seq'], e(who), e(fmt_utc(m['dt']) or m['created_raw'] or 'unknown time'), e(fmt_chicago(m['dt'])),
            e((' | mode ' + m['mode']) if m['mode'] else '')))
        if m['posts']:
            B.append('<div class="small">Referenced X posts: ' + ' '.join('<a href="' + e(post_url(p)) + '">' + e(p) + '</a>' for p in m['posts']) + '</div>')
        for a in m['atts']:
            s = 'Attachment: ' + e(' | '.join(x for x in (a['fileName'], a['mimeType'], a['mediaId']) if x))
            if a['url'].startswith('http'):
                s += ' <a href="' + e(a['url']) + '">' + e(a['url']) + '</a>'
            for f in media_by_id.get(a['mediaId'], []):
                rel = os.path.relpath(f['path'], '.')
                s += ' | archive file: <a href="' + up + '../' + e(rel) + '">' + e(f['name']) + '</a>'
            B.append('<div class="small">' + s + '</div>')
        B.append('<pre class="txt">' + (e(m['text']) if m['text'] != '' else '(empty message)') + '</pre>')
        B.append('</div>')
    body = '\n'.join(B)
    doc, _ = page(c['name'] + ' - Grok conversation ' + c['chat'], body)
    with open(os.path.join(root, c['html']), 'w', encoding='utf-8') as f:
        f.write(doc)


TSV_FIELDS = [
    ('n', 'row number, conversations in order of start time'),
    ('start_utc', 'time of the first message, UTC'),
    ('end_utc', 'time of the last message, UTC'),
    ('start_chicago', 'time of the first message, America/Chicago, with CST or CDT'),
    ('end_chicago', 'time of the last message, America/Chicago, with CST or CDT'),
    ('messages', 'number of messages in the conversation'),
    ('user_messages', 'messages sent by you'),
    ('grok_messages', 'messages sent by Grok'),
    ('characters', 'total characters of message text'),
    ('empty_messages', 'messages whose text is empty'),
    ('attachments', 'number of attachments'),
    ('provisional_name', 'DERIVED name: opening words of the first user message. Not a title given by Grok; the archive has none'),
    ('name_basis', 'which message the provisional name came from'),
    ('chat_id', 'chatId from the archive (a number; grok.com uses different UUID ids)'),
    ('referenced_posts', 'number of distinct X posts referenced'),
    ('referenced_post_urls', 'URLs of referenced X posts, separated by spaces'),
    ('conversation_file', 'readable plain-text file, path relative to this library folder'),
    ('conversation_page', 'readable HTML page, path relative to this library folder'),
]


def write_tsv(root, convs, src_info, through):
    L = []
    L.append('# Grok conversations on X: list of conversations')
    L.append('# provenance: built by ' + PROGRAM + ' version ' + VERSION + ' from ' + ', '.join(s['path'] for s in src_info))
    for s in src_info:
        L.append('# source: %s  bytes %d  sha256 %s' % (s['path'], s['bytes'], s['sha256']))
    L.append('# built: ' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z') + ' (local time of this computer)')
    L.append('# latest message date (UTC): ' + through)
    L.append('# conversations: %d  messages: %d' % (len(convs), sum(c['n'] for c in convs)))
    L.append('# private: this file contains the opening words of your conversations. Keep it on your own computer unless you decide otherwise.')
    L.append('# delimiter: tab. Lines starting with # are comments.')
    L.append('# fields:')
    for k, d in TSV_FIELDS:
        L.append('#   ' + k + ' = ' + d)
    L.append('\t'.join(k for k, _ in TSV_FIELDS))
    for c in convs:
        row = {
            'n': c['i'] + 1, 'start_utc': fmt_utc(c['start']), 'end_utc': fmt_utc(c['end']),
            'start_chicago': fmt_chicago(c['start']), 'end_chicago': fmt_chicago(c['end']),
            'messages': c['n'], 'user_messages': c['n_user'], 'grok_messages': c['n_grok'],
            'characters': c['chars'], 'empty_messages': c['empty'], 'attachments': c['atts'],
            'provisional_name': c['name'], 'name_basis': c['basis'], 'chat_id': c['chat'],
            'referenced_posts': len(c['posts']), 'referenced_post_urls': ' '.join(post_url(p) for p in c['posts']),
            'conversation_file': c['md'], 'conversation_page': c['html'],
        }
        L.append('\t'.join(tsv_cell(row[k]) for k, _ in TSV_FIELDS))
    with open(os.path.join(root, 'grok-conversations.tsv'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


def write_jsonl(root, msgs):
    with open(os.path.join(root, 'grok-messages.jsonl'), 'w', encoding='utf-8') as f:
        for m in msgs:
            f.write(json.dumps(m['raw'], ensure_ascii=False) + '\n')
    with open(os.path.join(root, 'grok-messages-order.tsv'), 'w', encoding='utf-8') as f:
        f.write('# One row per line of grok-messages.jsonl, same order (sorted by time, then you before Grok, then file order).\n')
        f.write('# jsonl_line\tsource_file\trecord_index_in_source (from 0)\tchat_id\tposition_in_conversation\n')
        for n, m in enumerate(msgs, 1):
            f.write('\t'.join(tsv_cell(x) for x in (n, m['source'], m['index'], m['chat'], m['seq'])) + '\n')


def write_db(root, convs, msgs, media):
    path = os.path.join(root, 'grok-library.sqlite')
    db = sqlite3.connect(path)
    db.executescript('''
    CREATE TABLE conversations(chat_id TEXT PRIMARY KEY, provisional_name TEXT, name_basis TEXT,
      start_utc TEXT, end_utc TEXT, start_chicago TEXT, end_chicago TEXT,
      messages INTEGER, user_messages INTEGER, grok_messages INTEGER, characters INTEGER,
      referenced_posts INTEGER, conversation_file TEXT, conversation_page TEXT);
    CREATE TABLE messages(message_row INTEGER PRIMARY KEY, chat_id TEXT, position INTEGER,
      created_utc TEXT, created_chicago TEXT, created_raw TEXT, sender TEXT, grok_mode TEXT,
      characters INTEGER, message TEXT, account_id TEXT, source_file TEXT, source_index INTEGER, raw_json TEXT);
    CREATE TABLE post_references(message_row INTEGER, chat_id TEXT, post_id TEXT, post_url TEXT);
    CREATE TABLE attachments(message_row INTEGER, chat_id TEXT, file_name TEXT, media_id TEXT, mime_type TEXT, url TEXT);
    CREATE TABLE media_files(path TEXT, bytes INTEGER, matched_id TEXT, match_kind TEXT);
    CREATE INDEX ix_messages_chat ON messages(chat_id, position);
    CREATE INDEX ix_posts_chat ON post_references(chat_id);
    ''')
    for c in convs:
        db.execute('INSERT INTO conversations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (
            c['chat'], c['name'], c['basis'], fmt_utc(c['start']), fmt_utc(c['end']), fmt_chicago(c['start']),
            fmt_chicago(c['end']), c['n'], c['n_user'], c['n_grok'], c['chars'], len(c['posts']), c['md'], c['html']))
    row_of = {}
    n = 0
    for m in msgs:
        n += 1
        row_of[id(m)] = n
        db.execute('INSERT INTO messages VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (
            n, m['chat'], m['seq'], fmt_utc(m['dt']), fmt_chicago(m['dt']), m['created_raw'], m['sender'], m['mode'],
            len(m['text']), m['text'], m['account'], m['source'], m['index'], json.dumps(m['raw'], ensure_ascii=False)))
        for p in m['posts']:
            db.execute('INSERT INTO post_references VALUES (?,?,?,?)', (n, m['chat'], p, post_url(p)))
        for a in m['atts']:
            db.execute('INSERT INTO attachments VALUES (?,?,?,?,?,?)', (n, m['chat'], a['fileName'], a['mediaId'], a['mimeType'], a['url']))
    for f in media:
        db.execute('INSERT INTO media_files VALUES (?,?,?,?)', (f['path'], f['bytes'], f.get('match', ''), f.get('match_kind', '')))
    fts = 'yes'
    try:
        db.execute("CREATE VIRTUAL TABLE messages_fts USING fts5(message, content='messages', content_rowid='message_row', tokenize='unicode61')")
        db.execute("INSERT INTO messages_fts(messages_fts) VALUES ('rebuild')")
    except sqlite3.Error as ex:
        fts = 'no (' + str(ex) + ')'
        try:
            db.execute('DROP TABLE IF EXISTS messages_fts')
        except sqlite3.Error:
            pass
    db.execute('CREATE TABLE library_info(key TEXT, value TEXT)')
    db.commit()
    db.close()
    return fts


def db_info(root, pairs):
    db = sqlite3.connect(os.path.join(root, 'grok-library.sqlite'))
    for k, v in pairs:
        db.execute('INSERT INTO library_info VALUES (?,?)', (k, str(v)))
    db.commit()
    db.close()


# ---------------------------------------------------------------- index.html

INDEX_JS = r"""
var ROWS = [];
var sortKey = 'start_utc', sortDir = 1;
var shardLoaded = {};
var shardData = {};
function $(id){ return document.getElementById(id); }
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function loadScript(src, ok, fail){
  var s = document.createElement('script'); s.src = src;
  s.onload = function(){ ok(); }; s.onerror = function(){ fail(); };
  document.head.appendChild(s);
}
function receiveShard(n, rows){ shardData[n] = rows; }
function init(){
  loadScript('search/conversations.js', function(){ ROWS = window.GROK_CONVERSATIONS || []; fillYears(); render(); },
    function(){ $('status').textContent = 'Could not load search/conversations.js. Keep the whole library folder together.'; });
}
function fillYears(){
  var ys = {};
  ROWS.forEach(function(r){ ys[r.start_utc.slice(0,4) || 'undated'] = 1; });
  var sel = $('year');
  Object.keys(ys).sort().forEach(function(y){ var o = document.createElement('option'); o.value = y; o.textContent = y; sel.appendChild(o); });
}
function setSort(k){ if (sortKey === k) { sortDir = -sortDir; } else { sortKey = k; sortDir = 1; } render(); }
function filtered(){
  var q = $('filter').value.toLowerCase().trim();
  var y = $('year').value;
  var p = $('posts').checked;
  var words = q ? q.split(/\s+/) : [];
  return ROWS.filter(function(r){
    if (y && (r.start_utc.slice(0,4) || 'undated') !== y) return false;
    if (p && !r.posts) return false;
    var hay = (r.name + ' ' + r.chat_id + ' ' + r.start_utc + ' ' + r.start_chicago).toLowerCase();
    for (var i = 0; i < words.length; i++) { if (hay.indexOf(words[i]) < 0) return false; }
    return true;
  });
}
function render(list, extra){
  var rows = list || filtered();
  rows = rows.slice().sort(function(a,b){
    var x = a[sortKey], y = b[sortKey];
    if (typeof x === 'string') { x = x.toLowerCase(); y = String(y).toLowerCase(); }
    return (x < y ? -1 : x > y ? 1 : 0) * sortDir;
  });
  var h = [];
  rows.forEach(function(r){
    h.push('<tr><td>' + esc(r.start_utc) + '</td><td>' + esc(r.start_chicago) + '</td><td>' + esc(r.end_utc) + '</td>' +
      '<td><a href="' + esc(r.page) + '">' + esc(r.name) + '</a><br><a class="small" href="' + esc(r.file) + '">plain text</a></td>' +
      '<td>' + r.messages + '</td><td>' + r.characters + '</td><td>' + r.posts + '</td><td>' + esc(r.chat_id) + '</td>' +
      (extra ? '<td>' + extra(r) + '</td>' : '') + '</tr>');
  });
  $('count').textContent = rows.length + ' of ' + ROWS.length + ' conversations shown';
  $('rows').innerHTML = h.join('');
  $('extrahead').style.display = extra ? '' : 'none';
}
function words(s){ return s.toLowerCase().match(/[\p{L}\p{N}_]+/gu) || s.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean); }
function doSearch(){
  var q = $('search').value.trim();
  if (!q) { $('status').textContent = ''; render(); return; }
  var terms = words(q);
  if (!terms.length) { return; }
  $('status').textContent = 'Searching ...';
  var need = [];
  for (var i = 0; i < window.GROK_SHARDS; i++) { if (!shardLoaded[i]) need.push(i); }
  var left = need.length, failed = false;
  if (!left) { runSearch(terms, q); return; }
  need.forEach(function(n){
    loadScript('search/text-' + ('000' + n).slice(-3) + '.js', function(){ shardLoaded[n] = 1; if (--left === 0 && !failed) runSearch(terms, q); },
      function(){ failed = true; $('status').textContent = 'Could not load the search data in the search folder.'; });
  });
}
function runSearch(terms, q){
  var hits = {};
  var phrase = q.toLowerCase();
  var usePhrase = /^".*"$/.test(q.trim());
  if (usePhrase) phrase = phrase.replace(/^"|"$/g, '');
  for (var n in shardData) {
    shardData[n].forEach(function(row){
      var ci = row[0], text = row[2], low = text.toLowerCase();
      var ok = usePhrase ? low.indexOf(phrase) >= 0 : terms.every(function(t){ return low.indexOf(t) >= 0; });
      if (!ok) return;
      var h = hits[ci] || (hits[ci] = {count: 0, snip: ''});
      h.count++;
      if (!h.snip) {
        var at = low.indexOf(usePhrase ? phrase : terms[0]);
        var a = Math.max(0, at - 80), b = Math.min(text.length, at + 160);
        h.snip = (a > 0 ? '...' : '') + text.slice(a, b) + (b < text.length ? '...' : '');
        h.pos = row[1];
      }
    });
  }
  var base = filtered();
  var list = base.filter(function(r){ return hits[r.i]; });
  render(list, function(r){ var h = hits[r.i]; return h.count + ' message(s). ...' + esc(h.snip) + '...'; });
  $('status').textContent = 'Full-text search for ' + JSON.stringify(q) + ': ' + list.length + ' conversations.';
}
window.onload = init;
"""


def write_index(root, convs, through, fts):
    rows = []
    for c in convs:
        rows.append({'i': c['i'], 'start_utc': fmt_utc(c['start']), 'start_chicago': fmt_chicago(c['start']),
                     'end_utc': fmt_utc(c['end']), 'name': c['name'], 'messages': c['n'], 'characters': c['chars'],
                     'posts': len(c['posts']), 'chat_id': c['chat'], 'page': c['html'], 'file': c['md']})
    sd = os.path.join(root, 'search')
    os.makedirs(sd, exist_ok=True)
    with open(os.path.join(sd, 'conversations.js'), 'w', encoding='utf-8') as f:
        f.write('window.GROK_CONVERSATIONS = ' + js_json(rows) + ';\n')
    # text shards: [conversation index, position, text]
    shard, size, nsh = [], 0, 0

    def flush():
        nonlocal shard, size, nsh
        with open(os.path.join(sd, 'text-%03d.js' % nsh), 'w', encoding='utf-8') as f:
            f.write('receiveShard(%d, %s);\n' % (nsh, js_json(shard)))
        nsh += 1
        shard, size = [], 0
    for c in convs:
        for m in c['msgs']:
            if not m['text']:
                continue
            shard.append([c['i'], m['seq'], m['text']])
            size += len(m['text'])
            if size >= SHARD_CHARS:
                flush()
    if shard or nsh == 0:
        flush()
    with open(os.path.join(sd, 'shards.js'), 'w', encoding='utf-8') as f:
        f.write('window.GROK_SHARDS = %d;\n' % nsh)

    e = html.escape
    heads = [('start_utc', 'Start (UTC)'), ('start_chicago', 'Start (Chicago)'), ('end_utc', 'End (UTC)'),
             ('name', 'Provisional name (derived from opening words)'), ('messages', 'Messages'),
             ('characters', 'Characters'), ('posts', 'Posts'), ('chat_id', 'Chat id')]
    th = ''.join('<th><button type="button" onclick="setSort(\'%s\')">%s</button></th>' % (k, e(t)) for k, t in heads)
    body = (
        '<h1>Your Grok conversations on X</h1>'
        '<p class="note">Private library on this computer, built from your X archive, messages through ' + e(through) +
        ' (UTC). ' + str(len(convs)) + ' conversations. Names are provisional: the opening words of the first message you wrote. '
        'The archive has no titles from Grok. Nothing here is sent anywhere.</p>'
        '<p><label for="filter">Filter the list (name, chat id, date):</label> <input id="filter" size="30" oninput="render()"> '
        '<label for="year">Year:</label> <select id="year" onchange="render()"><option value="">all</option></select> '
        '<label><input type="checkbox" id="posts" onchange="render()"> only conversations that reference X posts</label></p>'
        '<p><label for="search">Full-text search in all messages:</label> <input id="search" size="30" onkeydown="if(event.key===\'Enter\'){doSearch();}"> '
        '<input type="button" value="Search" onclick="doSearch()"> <input type="button" value="Clear" onclick="$(\'search\').value=\'\';$(\'status\').textContent=\'\';render();"></p>'
        '<p id="status" class="meta"></p><p id="count" class="meta"></p>'
        '<p class="small">Click a column heading to sort. Click a name to read the conversation. '
        'Other files in this folder: grok-conversations.tsv (list), grok-library.sqlite (database), grok-messages.jsonl (every record, unchanged), README.txt.</p>'
        '<table><thead><tr>' + th + '<th id="extrahead" style="display:none">Matches</th></tr></thead><tbody id="rows"></tbody></table>'
        '<script src="search/shards.js"></script>\n<script>' + INDEX_JS + '</script>'
    )
    doc, _ = page('Your Grok conversations on X', body)
    with open(os.path.join(root, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(doc)
    return nsh


# ---------------------------------------------------------------- verification

def verify(root, src_info, msgs, convs):
    res = []
    # recount source independently
    _, records = load_sources()
    src_n = len(records)
    src_chars = 0
    src_chats = set()
    src_posts = 0
    src_atts = 0
    for _, _, raw in records:
        g = inner(raw)
        t = g.get('message')
        src_chars += len(t) if isinstance(t, str) else 0
        src_chats.add('' if g.get('chatId') is None else str(g.get('chatId')) or '(no chat id)')
        src_posts += len([p for p in as_list(g.get('postIds')) if p not in (None, '')])
        src_atts += len(as_list(g.get('attachments')))
    res.append(('messages in source', src_n, len(msgs)))
    res.append(('conversations in source', len(src_chats), len(convs)))
    res.append(('characters of message text in source', src_chars, sum(len(m['text']) for m in msgs)))
    res.append(('post references in source', src_posts, sum(len(m['posts']) for m in msgs)))
    res.append(('attachments in source', src_atts, sum(len(m['atts']) for m in msgs)))
    with open(os.path.join(root, 'grok-messages.jsonl'), encoding='utf-8') as f:
        lines = [json.loads(x) for x in f if x.strip()]
    res.append(('records in grok-messages.jsonl', src_n, len(lines)))
    canon = lambda r: json.dumps(r, ensure_ascii=False, sort_keys=True)
    same = sorted(map(canon, lines)) == sorted(canon(r) for _, _, r in records)
    res.append(('grok-messages.jsonl records identical to source records (yes=1)', 1, 1 if same else 0))
    db = sqlite3.connect(os.path.join(root, 'grok-library.sqlite'))
    res.append(('rows in database table messages', src_n, db.execute('SELECT COUNT(*) FROM messages').fetchone()[0]))
    res.append(('rows in database table conversations', len(src_chats), db.execute('SELECT COUNT(*) FROM conversations').fetchone()[0]))
    res.append(('characters in database messages', src_chars, db.execute('SELECT COALESCE(SUM(characters),0) FROM messages').fetchone()[0]))
    res.append(('rows in database table post_references', src_posts, db.execute('SELECT COUNT(*) FROM post_references').fetchone()[0]))
    res.append(('rows in database table attachments', src_atts, db.execute('SELECT COUNT(*) FROM attachments').fetchone()[0]))
    db.close()
    md = 0
    for c in convs:
        if os.path.isfile(os.path.join(root, c['md'])) and os.path.isfile(os.path.join(root, c['html'])):
            md += 1
    res.append(('conversations with a text file and a page', len(convs), md))
    ok = all(a == b for _, a, b in res)
    return ok, res


def write_readme(root, src_info, msgs, convs, through, fts, media_folder, media, ok, res, nsh, seconds):
    L = []
    A = L.append
    A('Grok conversation library, messages through ' + through + ' (UTC)')
    A('=' * 60)
    A('')
    A('PRIVATE. This folder holds the full text of your Grok conversations. It stays on this computer')
    A('unless you decide to share any part of it.')
    A('')
    A('Provenance')
    A('----------')
    A('Built by ' + PROGRAM + ' version ' + VERSION + ' (MIT license), written by Grok Bot for Richard Collins,')
    A('The Internet Foundation, December 30, 2026. Built on ' +
      datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z') + ' (local time of this computer).')
    A('Source files (read only, never changed):')
    for s in src_info:
        A('  %s  %d bytes  sha256 %s' % (s['path'], s['bytes'], s['sha256']))
    A('Media folder: ' + (media_folder + ' (%d files)' % len(media) if media_folder else 'none found'))
    A('')
    A('What is in this folder')
    A('----------------------')
    A('index.html                 Open this in your browser. Sortable, filterable list of conversations,')
    A('                           with full-text search. Works straight from the file, no server, no network.')
    A('grok-conversations.tsv     One row per conversation, tab separated, with a header that explains each field.')
    A('conversations/YYYY/MM/     One plain-text file (.md) and one page (.html) per conversation,')
    A('                           named by start date, start time (UTC) and a short slug from the opening words.')
    A('grok-messages.jsonl        Every message record exactly as in the archive, one JSON record per line,')
    A('                           sorted by time. grok-messages-order.tsv tells where each line came from.')
    A('grok-library.sqlite        SQLite database: conversations, messages, post_references, attachments,')
    A('                           media_files, library_info' + (', and messages_fts (full-text index).' if fts == 'yes' else '.'))
    A('search/                    Data for the search in index.html.')
    A('media-files.tsv            Media files found in the archive and what they were matched to (if any).')
    A('README.txt                 This file.')
    A('')
    A('Method')
    A('------')
    A('1. The source is read as text; the "window.YTD... = " prefix is removed and the JSON is parsed.')
    A('2. Each record is unwrapped from {"grokChatItem": {...}}.')
    A('3. Messages are grouped by chatId and sorted by createdAt. When times are equal, your message comes')
    A('   before Grok\'s reply; remaining ties keep the order in the file. The file order itself is not trusted.')
    A('4. The provisional name is the first 12 words (at most 100 characters) of the first message you wrote')
    A('   in the conversation. It is derived here; it is not a title from Grok. The archive has no titles.')
    A('5. Times are shown in UTC and in America/Chicago (CST or CDT).')
    A('6. Referenced posts are linked as https://x.com/i/status/<post id>.')
    A('7. chatId in the X archive is a number. Conversations on grok.com use different ids (UUIDs), so the')
    A('   two cannot be matched by id alone; match by date, time and opening words.')
    A('')
    A('Counts')
    A('------')
    A('conversations: %d' % len(convs))
    A('messages: %d' % len(msgs))
    A('characters of message text: %d' % sum(len(m['text']) for m in msgs))
    A('empty messages: %d' % sum(1 for m in msgs if m['text'] == ''))
    dts = [m['dt'] for m in msgs if m['dt']]
    A('earliest message (UTC): ' + (fmt_utc(min(dts)) if dts else 'none'))
    A('latest message (UTC):   ' + (fmt_utc(max(dts)) if dts else 'none'))
    A('messages without a readable time: %d' % sum(1 for m in msgs if not m['dt']))
    A('messages that reference X posts: %d' % sum(1 for m in msgs if m['posts']))
    A('attachments: %d' % sum(len(m['atts']) for m in msgs))
    A('full-text index in the database (FTS5): ' + fts)
    A('search data files for index.html: %d' % nsh)
    A('build time: %.1f seconds' % seconds)
    A('')
    A('Verification: totals compared with the source')
    A('---------------------------------------------')
    A('%-62s %12s %12s  %s' % ('check', 'source', 'library', 'result'))
    for name, a, b in res:
        A('%-62s %12d %12d  %s' % (name, a, b, 'OK' if a == b else 'MISMATCH'))
    A('All checks passed.' if ok else 'SOME CHECKS DID NOT MATCH. Please keep this file and report it.')
    A('')
    A('Searching')
    A('---------')
    A('In the browser: open index.html and use the search box.')
    A('In the terminal, from the archive folder (all words must appear in a message):')
    A('    python3 gc.py gravity waves')
    A('The results are written to a dated file in this folder; the terminal shows only its name.')
    A('For a phrase, use quotes:  python3 gc.py "gravity waves"')
    A('')
    A('Example SQL queries (with the sqlite3 program, or any SQLite viewer)')
    A('-------------------------------------------------------------------')
    A('sqlite3 grok-library.sqlite')
    A('')
    A('-- conversations per month')
    A("SELECT substr(start_utc,1,7) AS month, COUNT(*) FROM conversations GROUP BY month;")
    A('')
    A('-- the 20 longest conversations')
    A('SELECT start_utc, messages, provisional_name FROM conversations ORDER BY messages DESC LIMIT 20;')
    A('')
    A('-- full-text search (if FTS5 is available), newest first')
    A("SELECT m.created_utc, m.chat_id, m.sender, substr(m.message,1,120) FROM messages_fts f")
    A("  JOIN messages m ON m.message_row = f.rowid WHERE messages_fts MATCH 'gravity waves'")
    A('  ORDER BY m.created_utc DESC;')
    A('')
    A('-- conversations that reference X posts')
    A('SELECT c.start_utc, c.provisional_name, p.post_url FROM post_references p')
    A('  JOIN conversations c ON c.chat_id = p.chat_id ORDER BY c.start_utc;')
    A('')
    A('-- recover the original records exactly')
    A('SELECT raw_json FROM messages ORDER BY message_row;')
    A('')
    A('Rebuilding')
    A('----------')
    A('Running  python3 gc.py  again builds this folder anew from the archive. Search result files from')
    A('earlier searches are kept. Nothing in the archive is changed.')
    with open(os.path.join(root, 'README.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


def write_media_tsv(root, folder, media):
    L = ['# Media files in the X archive Grok media folder, and what each was matched to.',
         '# The archive README says the numeric part of a media file name corresponds to a message,',
         '# but grok-chat-item.js has no message id. Matching is tried by attachment mediaId, then by chatId.',
         '# media folder: ' + (folder or 'none found'),
         'path\tbytes\tmatched_id\tmatch_kind']
    for f in media:
        L.append('\t'.join(tsv_cell(x) for x in (f['path'], f['bytes'], f.get('match', ''), f.get('match_kind', '') or 'not matched')))
    with open(os.path.join(root, 'media-files.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- library discovery

def find_libraries(where='.'):
    out = []
    for n in sorted(os.listdir(where)):
        p = os.path.join(where, n)
        if n.startswith(LIB_PREFIX) and os.path.isdir(p) and os.path.isfile(os.path.join(p, MARKER)):
            out.append(p)
    return out


def latest_library():
    libs = find_libraries()
    if not libs:
        return None
    return sorted(libs)[-1]


# ---------------------------------------------------------------- build

def build():
    src_info, msgs, convs = build_model()
    dts = [m['dt'] for m in msgs if m['dt']]
    through = max(dts).strftime('%Y-%m-%d') if dts else 'undated'
    final = LIB_PREFIX + through
    if os.path.exists(final) and not os.path.isfile(os.path.join(final, MARKER)):
        raise LibraryError('A folder named ' + final + ' already exists but was not made by this program. '
                           'Nothing was changed. Rename that folder and run again.')
    tmp = '.' + final + '.building'
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    os.makedirs(tmp)
    try:
        media_folder, media = index_media()
        media_ids = set(a['mediaId'] for m in msgs for a in m['atts'] if a['mediaId'])
        chat_ids = set(c['chat'] for c in convs)
        match_media(media, media_ids, chat_ids)
        media_by_id = {}
        for f in media:
            if f.get('match_kind') == 'attachment mediaId':
                media_by_id.setdefault(f['match'], []).append(f)
        for i, c in enumerate(convs):
            write_conversation_files(tmp, c, media_by_id, convs[i - 1] if i > 0 else None,
                                     convs[i + 1] if i + 1 < len(convs) else None)
        write_tsv(tmp, convs, src_info, through)
        write_jsonl(tmp, msgs)
        fts = write_db(tmp, convs, msgs, media)
        write_media_tsv(tmp, media_folder, media)
        nsh = write_index(tmp, convs, through, fts)
        ok, res = verify(tmp, src_info, msgs, convs)
        db_info(tmp, [('program', PROGRAM), ('version', VERSION), ('through_utc', through),
                      ('conversations', len(convs)), ('messages', len(msgs)), ('fts5', fts),
                      ('verification', 'passed' if ok else 'MISMATCH')] +
                [('source ' + s['path'] + ' sha256', s['sha256']) for s in src_info])
        write_readme(tmp, src_info, msgs, convs, through, fts, media_folder, media, ok, res, nsh, time.time() - T0)
        with open(os.path.join(tmp, MARKER), 'w', encoding='utf-8') as f:
            json.dump({'program': PROGRAM, 'version': VERSION, 'through_utc': through,
                       'conversations': len(convs), 'messages': len(msgs), 'verification_passed': ok}, f, indent=1)
        # keep earlier search results
        if os.path.isdir(final):
            for n in os.listdir(final):
                if n.startswith('grok-search-') and n.endswith('.txt'):
                    shutil.copy2(os.path.join(final, n), os.path.join(tmp, n))
        old = None
        if os.path.isdir(final):
            old = '.' + final + '.previous'
            if os.path.exists(old):
                shutil.rmtree(old)
            os.rename(final, old)
        os.rename(tmp, final)
        if old:
            shutil.rmtree(old)
    except Exception:
        if os.path.isdir(tmp):
            shutil.rmtree(tmp, ignore_errors=True)
        raise
    return final, ok


# ---------------------------------------------------------------- search

def search(terms):
    lib = latest_library()
    if not lib:
        # maybe run inside the library folder itself
        if os.path.isfile(MARKER) and os.path.isfile('grok-library.sqlite'):
            lib = '.'
        else:
            raise LibraryError('No library folder found here. First run  python3 gc.py  with no words, '
                               'inside the unzipped X archive folder, to build the library.')
    dbp = os.path.join(lib, 'grok-library.sqlite')
    db = sqlite3.connect(dbp)
    db.row_factory = sqlite3.Row
    phrase = None
    words_ = []
    for t in terms:
        if ' ' in t.strip():
            phrase = t.strip()
        else:
            words_.append(t.strip())
    words_ = [w for w in words_ if w]
    method = ''
    rows = []
    fts_ok = db.execute("SELECT COUNT(*) FROM sqlite_master WHERE name='messages_fts'").fetchone()[0] > 0
    if fts_ok:
        try:
            q = ' AND '.join('"' + w.replace('"', '""') + '"' for w in words_)
            if phrase:
                q = (q + ' AND ' if q else '') + '"' + phrase.replace('"', '""') + '"'
            rows = db.execute("SELECT m.* FROM messages_fts f JOIN messages m ON m.message_row = f.rowid "
                              "WHERE messages_fts MATCH ? ORDER BY m.created_utc", (q,)).fetchall()
            method = 'SQLite full-text index (FTS5), checked against the message text'
            if phrase:
                rows = [r for r in rows if phrase.lower() in (r['message'] or '').lower()]
        except sqlite3.Error:
            fts_ok = False
    need = [w.lower() for w in words_] + ([phrase.lower()] if phrase else [])
    if not fts_ok:
        rows = db.execute('SELECT * FROM messages ORDER BY created_utc').fetchall()
        method = 'plain scan of all messages (FTS5 not available)'
    # Every word (and the phrase) must appear somewhere in the message, any case.
    rows = [r for r in rows if all(w in (r['message'] or '').lower() for w in need)]
    if fts_ok:
        # FTS5 finds whole words and word beginnings only, so a word that is only part of a longer
        # word (for example "ravity" inside "gravity") is added by checking the text itself.
        ids = set(r['message_row'] for r in rows)
        scan = db.execute('SELECT * FROM messages ORDER BY created_utc').fetchall()
        extra = [r for r in scan if r['message_row'] not in ids and all(w in (r['message'] or '').lower() for w in need)]
        if extra:
            rows = sorted(rows + extra, key=lambda r: (r['created_utc'] or '', r['message_row']))
    method += '; every word must appear somewhere in the message, any case'
    conv = {r['chat_id']: r for r in db.execute('SELECT * FROM conversations')}
    stamp = datetime.datetime.now().astimezone().strftime('%Y-%m-%d-%H%M%S')
    slug = slugify(' '.join(terms), 30)
    if slug == 'conversation':
        slug = 'words'
    name = 'grok-search-' + stamp + '-' + slug + '.txt'
    path = os.path.join(lib, name)
    chats = []
    for r in rows:
        if r['chat_id'] not in chats:
            chats.append(r['chat_id'])
    L = []
    A = L.append
    A('Search of your Grok conversation library')
    A('Search words: ' + ' '.join(terms))
    A('Searched: ' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z') + ' (local time of this computer)')
    A('Library: ' + os.path.basename(os.path.abspath(lib)))
    A('Method: ' + method)
    A('Matching messages: %d in %d conversations' % (len(rows), len(chats)))
    if len(rows) > MAX_RESULTS:
        A('Only the first %d matching messages are listed below.' % MAX_RESULTS)
    A('')
    A('Conversations with matches')
    A('start (UTC)\tstart (Chicago)\tmatching messages\tprovisional name (derived)\tchat id\tpage')
    for cid in chats:
        c = conv.get(cid)
        k = sum(1 for r in rows if r['chat_id'] == cid)
        if c:
            A('\t'.join(tsv_cell(x) for x in (c['start_utc'], c['start_chicago'], k, c['provisional_name'], cid, c['conversation_page'])))
    A('')
    A('Matching messages')
    for r in rows[:MAX_RESULTS]:
        c = conv.get(r['chat_id'])
        who = 'You' if (r['sender'] or '').lower() == 'user' else ('Grok' if (r['sender'] or '').lower() in ('agent', 'grok') else r['sender'])
        A('-' * 72)
        A('%s UTC | %s | %s | conversation: %s' % (r['created_utc'], r['created_chicago'], who,
                                                         c['provisional_name'] if c else r['chat_id']))
        if c:
            A('page: ' + c['conversation_page'])
        text = r['message'] or ''
        low = text.lower()
        first = [w.lower() for w in words_] + ([phrase.lower()] if phrase else [])
        at = min([low.find(w) for w in first if low.find(w) >= 0] or [0])
        a = max(0, at - 200)
        b = min(len(text), at + 400)
        A(('...' if a > 0 else '') + text[a:b].strip() + ('...' if b < len(text) else ''))
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    db.close()
    return os.path.join(os.path.basename(os.path.abspath(lib)), name) if lib != '.' else name


# ---------------------------------------------------------------- main

def write_error(text):
    name = 'grok-library-error-' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d-%H%M%S') + '.txt'
    k = 2
    while os.path.exists(name):
        name = 'grok-library-error-' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d-%H%M%S') + '-' + str(k) + '.txt'
        k += 1
    with open(name, 'w', encoding='utf-8') as f:
        f.write('Grok conversation library: error\n')
        f.write('Time: ' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z') + '\n')
        f.write('Folder: ' + os.getcwd() + '\n\n')
        f.write(text + '\n')
    print(name)


def main(argv):
    try:
        if len(argv) > 1 and argv[1] in ('-h', '--help', 'help'):
            # help goes to a file too, to keep the terminal quiet
            name = 'grok-library-help.txt'
            with open(name, 'w', encoding='utf-8') as f:
                f.write(__doc__ or '')
                f.write('\nBuild:  python3 gc.py\nSearch: python3 gc.py gravity waves\n')
            print(name)
            return 0
        if len(argv) > 1:
            print(search(argv[1:]))
        else:
            final, ok = build()
            print(final)
            if not ok:
                # verification mismatch is reported in README; still show the folder
                pass
        return 0
    except LibraryError as ex:
        write_error(str(ex))
        return 1
    except Exception:
        write_error('Unexpected problem.\n\n' + traceback.format_exc())
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
