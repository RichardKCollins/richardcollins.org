import re,json,sys
def js_unescape_to_json(lit):
    # lit includes surrounding double quotes; convert JS-only escapes to JSON-valid
    def rep(m):
        e=m.group(0)
        if e.startswith('\\x'): return '\\u00'+e[2:]
        if e=="\\'": return "'"
        if e=='\\v': return '\\u000b'
        if e=='\\0': return '\\u0000'
        return e
    return re.sub(r'\\(?:x[0-9a-fA-F]{2}|\'|v|0|.)',rep,lit,flags=re.S)
def extract(path):
    h=open(path,encoding='utf8').read()
    m=re.search(r'name:"ArticleByTweetId"\},\$R\[\d+\]=\{kind:1,requestId:\d+,key:"(?:[^"\\]|\\.)*",result:\$R\[\d+\]=\{kind:0,value:"',h)
    if not m: return None
    s=m.end(); i=s
    while True:
        c=h[i]
        if c=='\\': i+=2; continue
        if c=='"': break
        i+=1
    lit=h[s-1:i+1]
    return json.loads(json.loads(js_unescape_to_json(lit)))
if __name__=='__main__':
    d=extract(sys.argv[1])
    json.dump(d,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
