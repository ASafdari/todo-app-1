"""Fail when any generated mockup has a mismatched or unclosed tag."""
import glob, html.parser, sys
VOID = {'input','br','hr','img','meta','link','use','path','circle','rect','source','line','polyline'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.st.append((t, s.getpos()))
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in VOID: return
        if s.st and s.st[-1][0]==t: s.st.pop()
        else: s.err.append(f'</{t}> at {s.getpos()} but open <{s.st[-1][0] if s.st else None}>')
bad = 0
root = sys.argv[1]
for f in [f'{root}/docs/ui/components.html'] + sorted(glob.glob(f'{root}/docs/ui/screens/*.html')):
    p = P(); p.feed(open(f, encoding='utf-8').read())
    left = [t for t, _ in p.st if t not in ('html','body')]
    if p.err or left:
        bad += 1; print(f.split('/')[-1], p.err[:3], 'unclosed:', left[:5])
print('nesting ok' if not bad else f'nesting FAILED in {bad} files'); sys.exit(1 if bad else 0)
