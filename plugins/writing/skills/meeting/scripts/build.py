#!/usr/bin/env python3
"""segments.json + claims.json -> 單檔 HTML；引文與原文不符就拒絕產出"""
import argparse, hashlib, json, os, re, sys, time
a = argparse.ArgumentParser(); a.add_argument('dir'); a.add_argument('--title', required=True); a.add_argument('-o', '--out', required=True)
a.add_argument('--key', help='核對進度的儲存名稱；重做同一場會議時沿用，標記才不會消失'); a.add_argument('--when', default='', help='開會時間 YYYY-MM-DD 或 YYYY-MM-DD HH:MM；不知道就省略')
a.add_argument('--people', default='', help='與會人員，例如 "Ann, Bob"；不知道就省略'); a = a.parse_args()
try:
    if a.when: time.strptime(a.when, '%Y-%m-%d %H:%M' if ' ' in a.when else '%Y-%m-%d'); assert len(a.when) in (10, 16)
except (ValueError, AssertionError): sys.exit(f'--when 要寫成 2026-01-05 或 2026-01-05 09:30，不是「{a.when}」')
J = json.load(open(os.path.join(a.dir, 'segments.json'), encoding='utf-8')); S = J['segments']; by = {s['id']: s for s in S}
C = json.load(open(os.path.join(a.dir, 'claims.json'), encoding='utf-8'))
err = []; cited = set(); top = []; n = nq = nf = 0; ids = set()
def flat(cs, l=0):
    for c in cs:
        yield l, c
        yield from flat(c.get('children') or [], l + 1)
# 陣列是只有摘要；物件是結論、行動、摘要三個區塊。結論沒有寫也留著，使用者可以自己填
blk = isinstance(C, dict)
if blk:
    if set(C) - {'conclusion', 'actions', 'summary'}: sys.exit('claims.json 只能有 conclusion、actions、summary 三個區塊')
    C = [dict(topic='', b='c', claims=C.get('conclusion', []))] + [dict(t, b='a') for t in C.get('actions', [])] + C.get('summary', [])
for t in C:
    out = []
    for l, c in flat(t['claims']):
        n += 1; w = f'第 {n} 點「{c.get("text", "")[:24]}」'
        if not c.get('text', '').strip(): err.append(f'{w}：沒有 text')
        # 只用來歸類的名字（例如負責人）不必有出處，出處寫在它的子重點
        if c.get('children') and not c.get('cites') and not c.get('flag'): n -= 1
        elif not c.get('cites') and not c.get('flag'): err.append(f'{w}：沒有出處，必須在 flag 說明')
        for i, q in c.get('cites', []):
            nq += 1
            if i not in by: err.append(f'{w}：沒有第 {i} 句')
            elif not q.strip() or q not in by[i]['text']:
                at = [s['id'] for s in S if q.strip() and q in s['text']]
                err.append(f'{w}：第 {i} 句沒有「{q}」' + (f'，它在第 {at[0]} 句' if at else '') + f'\n    原文：{by[i]["text"]}')
            cited.add(i)
        nf += bool(c.get('flag'))
        # 編號跟著文字走，不跟著順序：重排後打勾和更正才不會跑到別的重點上
        k = str(c.get('id') or hashlib.sha1(c.get('text', '').encode()).hexdigest()[:8])
        if k in ids: err.append(f'{w}：和另一點重複')
        ids.add(k)
        out.append(dict(id=k, x=c.get('text'), c=c.get('cites', []), **({'f': c['flag']} if c.get('flag') else {}), **({'l': l} if l else {})))
    if out or t.get('b') == 'c': top.append(dict(topic=t['topic'], claims=out, **({'b': t['b']} if t.get('b') else {})))
if err: sys.exit(f'{len(err)} 個問題，沒有產出頁面：\n' + '\n'.join(err))
if not n: sys.exit('claims.json 裡沒有重點')
cov = cited | {by[i]['twin'] for i in cited if by[i]['twin']} | {s['id'] for s in S if s['twin'] in cited}
D = dict(title=a.title, when=a.when, people=a.people.strip(), key=a.key or 'trace-' + hashlib.sha1((a.title + str(len(S)) + S[0]['text']).encode()).hexdigest()[:12], timed=J.get('timed', True), end=max(1, J['end']), est=J['estimated'], names=not J['dual'],
         seg=[[s['id'], s['t'], int(s['approx']), s['who'], s['text'], s['twin'], int(s['id'] in cov), s['play']] for s in S], top=top, nq=nq, blk=blk)
h = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'template.html'), encoding='utf-8').read()
h = h.replace('__TITLE__', re.sub(r'[&<>"]', lambda m: f'&#{ord(m[0])};', a.title)).replace('/*DATA*/null', json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
open(a.out, 'w', encoding='utf-8').write(h)
size = lambda ids: sum(len(by[i]['text']) for i in ids)
print(f'{a.out}\n{n} 個重點，{nq} 處引文全部與原文相符，{nf} 個待確認，摘要引用到的句子占全文 {size(cov) / max(1, size(by)):.0%}')
if blk: print(f'結論 {sum(len(c["x"]) for c in top[0]["claims"])} 字，行動 {sum(1 for t in top if t.get("b") == "a" for c in t["claims"] if c["c"] or c.get("f"))} 項')
