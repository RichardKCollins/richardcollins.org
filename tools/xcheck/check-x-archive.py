#!/usr/bin/env python3
# check-x-archive.py  (MIT license, Grok Bot for Richard Collins, 2026-12-30)
# Run inside an unzipped X archive folder (the one containing "data").
# Reads only post, article and Grok chat files. Changes nothing. Sends nothing.
# Writes two files in the current folder:
#   x-archive-check.txt  counts, date ranges and field names only (no message text)
#   grok-chat-list.tsv   one row per Grok conversation, with its opening words
import json, os, sys, glob, collections, datetime

def load(name):
    out = []
    base = name[:-3]
    for p in [os.path.join('data', name)] + sorted(glob.glob(os.path.join('data', base + '-part*.js'))):
        s = open(p, encoding='utf-8').read()
        i = s.find('=')
        body = s[i + 1:].strip().rstrip(';')
        d = json.loads(body) if body else []
        out.extend(d if isinstance(d, list) else [d])
    return out

def inner(r):
    if isinstance(r, dict) and len(r) == 1:
        v = next(iter(r.values()))
        if isinstance(v, dict):
            return v
    return r if isinstance(r, dict) else {}

def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + '.' + k if path else k)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v, path + '[]')
    else:
        yield path, o

def date(v):
    if v in (None, ''):
        return ''
    s = str(v)
    try:
        if s.isdigit():
            n = int(s)
            if n > 10**11: n /= 1000
            return datetime.datetime.fromtimestamp(n, datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
        if len(s) > 10 and s[4] == '-':
            return s[:19].replace('T', ' ')
        return datetime.datetime.strptime(s, '%a %b %d %H:%M:%S %z %Y').strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return ''

def get(r, *names):
    low = {k.lower(): v for k, v in r.items()}
    for n in names:
        if n.lower() in low and low[n.lower()] not in (None, ''):
            return low[n.lower()]
    return ''

def text_of(r):
    for k in ('full_text', 'message', 'text'):
        if isinstance(r.get(k), str):
            return r[k]
    for sub in ('core', 'noteTweetResults'):
        if isinstance(r.get(sub), dict) and isinstance(r[sub].get('text'), str):
            return r[sub]['text']
    return ''

def label(v):
    if isinstance(v, dict):
        vals = [str(x) for _, x in walk(v)]
        return (','.join(vals) or ','.join(v.keys()))[:40] or 'unknown'
    return str(v) if v not in (None, '') else 'unknown'

L = []
def say(s=''):
    L.append(s); print(s)

def section(title, name, datekeys, text=True):
    try:
        return _section(title, name, datekeys, text)
    except Exception as e:
        say('  COULD NOT READ: %s' % type(e).__name__); return []

def _section(title, name, datekeys, text=True):
    say(); say('== ' + title + ' (data/' + name + ')')
    if not os.path.exists(os.path.join('data', name)):
        say('  FILE NOT PRESENT'); return []
    recs = [inner(r) for r in load(name)]
    say('  records: %d' % len(recs))
    ds = sorted(d for d in (date(get(r, *datekeys)) for r in recs) if d)
    if ds:
        say('  earliest (UTC): ' + ds[0]); say('  latest (UTC):   ' + ds[-1])
        for y, c in sorted(collections.Counter(d[:4] for d in ds).items()):
            say('    %s: %d' % (y, c))
    if text and recs:
        lens = [len(text_of(r)) for r in recs]
        say('  records with text: %d' % sum(1 for n in lens if n))
        say('  longest text (characters): %d' % max(lens))
        say('  total text (characters): %d' % sum(lens))
    fields = collections.Counter()
    longest = collections.Counter()
    for r in recs:
        seen = set()
        for p, v in walk(r):
            seen.add(p)
            if isinstance(v, str): longest[p] = max(longest[p], len(v))
        fields.update(seen)
    say('  fields (name, records having it, longest value in characters):')
    for p in sorted(fields):
        say('    %s  %d  %d' % (p, fields[p], longest[p]))
    return recs

if not os.path.isdir('data'):
    sys.exit('Run this inside the archive folder that contains "data".')
say('X archive check, run ' + datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M %z'))

t = section('Posts', 'tweets.js', ['created_at'])
if t:
    rt = sum(1 for r in t if text_of(r).startswith('RT @'))
    rp = sum(1 for r in t if r.get('in_reply_to_status_id_str') or r.get('in_reply_to_user_id_str'))
    say('  reposts: %d' % rt); say('  replies: %d' % rp); say('  other posts: %d' % (len(t) - rt - rp))
    say('  posts ending in an ellipsis (possibly cut short here): %d' % sum(1 for r in t if text_of(r).rstrip().endswith('\u2026')))
section('Post headers', 'tweet-headers.js', ['createdAt', 'created_at'], text=False)
section('Long posts', 'note-tweet.js', ['createdAt'])
section('Community posts', 'community-tweet.js', ['created_at'])
a = section('Article records', 'article-metadata.js', ['createdAtMs', 'firstPublishedAtMs'], text=False)
if a:
    for k, c in collections.Counter(label(get(r, 'lifecycleState', 'visibility')) for r in a).most_common():
        say('  state %s: %d' % (k, c))
section('Article text', 'article.js', ['createdAt', 'created_at'], text=False)
g = section('Grok messages', 'grok-chat-item.js', ['createdAt'])
if g:
    for k, c in collections.Counter(label(r.get('sender')) for r in g).most_common():
        say('  sender %s: %d' % (k, c))
    say('  messages that reference X posts: %d' % sum(1 for r in g if r.get('postIds')))
    chats = collections.defaultdict(list)
    for r in g:
        chats[str(get(r, 'chatId') or 'unknown')].append(r)
    rows = []
    for cid, ms in chats.items():
        ms.sort(key=lambda r: date(r.get('createdAt')))
        first = next((text_of(r) for r in ms if text_of(r)), '')
        rows.append((date(ms[0].get('createdAt')), date(ms[-1].get('createdAt')), len(ms),
                     sum(len(text_of(r)) for r in ms), sum(1 for r in ms if r.get('postIds')), cid,
                     ' '.join(first.split())[:150]))
    rows.sort()
    say('  conversations: %d' % len(rows))
    for y, c in sorted(collections.Counter(r[0][:7] or 'unknown' for r in rows).items()):
        say('    conversations started %s: %d' % (y, c))
    with open('grok-chat-list.tsv', 'w', encoding='utf-8') as f:
        f.write('# Grok conversations in this X archive, one row per conversation. Times are UTC.\n')
        f.write('# source: data/grok-chat-item.js. opening_words = first 150 characters of the earliest message (the archive has no titles).\n')
        f.write('started_utc\tlast_utc\tmessages\tcharacters\tmessages_referencing_posts\tchat_id\topening_words\n')
        for r in rows:
            f.write('\t'.join(map(str, r)) + '\n')

with open('x-archive-check.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(L) + '\n')
print('\nWrote x-archive-check.txt' + (' and grok-chat-list.tsv' if g else ''))
