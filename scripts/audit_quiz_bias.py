from pathlib import Path
from collections import Counter, defaultdict
from html import unescape
import re
ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / 'blog/posts'

def text(s):
    return re.sub(r'\s+', '', unescape(re.sub(r'<[^>]+>', '', s)))

def attr(tag, name):
    m = re.search(r'\b' + re.escape(name) + r'="([^"]*)"', tag)
    return m.group(1) if m else ''

groups = defaultdict(lambda: {'n': 0, 'longest': 0, 'keys': Counter(), 'items': []})
all_n = all_longest = 0
for p in sorted(POSTS.glob('*.html')):
    episode = p.name[:3]
    src = p.read_text(encoding='utf-8')
    qs = list(re.finditer(r'<div\b(?=[^>]*\bclass="[^"]*\bquiz-question\b)(?=[^>]*\bid="(TOGAF-[^"]+)")[^>]*>(.*?)</div>', src, re.S))
    g = groups[episode]
    for m in qs:
        qid, body = m.group(1), m.group(2)
        details = re.search(r'<details\b(?=[^>]*\bclass="[^"]*\bquiz-answer\b)([^>]*)>', body, re.S)
        options = re.search(r'<ol\b(?=[^>]*\bclass="[^"]*\bquiz-options\b)[^>]*>(.*?)</ol>', body, re.S)
        if not details or not options:
            print('ERROR missing answer/options', qid)
            continue
        dtag = details.group(0)
        correct = attr(dtag, 'data-correct')
        if not correct:
            scores = dict(re.findall(r'([A-D]):([0-5])', attr(dtag, 'data-scores')))
            correct = next((letter for letter, score in scores.items() if score == '5'), '')
        answers = re.findall(r'<li\b[^>]*>(.*?)</li>', options.group(1), re.S)
        lengths = [len(text(x)) for x in answers]
        if len(lengths) != 4 or correct not in 'ABCD':
            print('ERROR malformed', qid, len(lengths), correct)
            continue
        g['n'] += 1
        g['keys'][correct] += 1
        all_n += 1
        if lengths[ord(correct)-65] == max(lengths) and lengths.count(max(lengths)) == 1:
            g['longest'] += 1
            all_longest += 1
            g['items'].append((qid, lengths, correct))
print(f'ALL {all_n} questions: uniquely-longest correct {all_longest} ({all_longest/all_n:.1%})')
for ep in sorted(groups):
    g=groups[ep]
    if g['n']:
        print(f"{ep}: {g['longest']}/{g['n']} ({g['longest']/g['n']:.1%}), keys={dict(sorted(g['keys'].items()))}")
        if g['longest']/g['n'] > .4:
            print('  OVER-40:', ', '.join(x[0] for x in g['items']))
late = []
for p in POSTS.glob('*.html'):
    if '2026-12-20' in p.read_text(encoding='utf-8'):
        late.append(p.name)
print('BLOG_POSTS_WITH_2026-12-20:', ', '.join(sorted(late)) if late else 'none')
