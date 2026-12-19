"""Blogger article structure, metadata, glossary and evidence checks (stdlib only).

This is not a substitute for original-source, pedagogical, or independent review.
Run without --require-all during drafting; require-all checks presence, not publication.
"""
import argparse
import csv
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--require-all", action="store_true")
args = ap.parse_args()

def read(path):
    with (ROOT/path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def verify(condition, message):
    if not condition:
        raise AssertionError(message)

class Node:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
    def has(self, cls):
        return cls in (self.attrs.get("class") or "").split()
    def nodes(self):
        yield self
        for ch in self.children:
            if isinstance(ch, Node):
                yield from ch.nodes()
    def text(self, excluded=()):
        if self.attrs.get("id") in excluded or self.has("source-list") or self.has("license-note") or self.has("togaf-note"):
            return ""
        return "".join(ch.text(excluded) if isinstance(ch, Node) else ch for ch in self.children)

class FragmentParser(HTMLParser):
    void = set("area base br col embed hr img input link meta param source track wbr".split())
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]
        self.comments = []
    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].children.append(n)
        if tag not in self.void:
            self.stack.append(n)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void:
            self.handle_endtag(tag)
    def handle_endtag(self, tag):
        verify(len(self.stack)>1 and self.stack[-1].tag==tag, f"unbalanced HTML: {tag}")
        self.stack.pop()
    def handle_data(self, data):
        self.stack[-1].children.append(data)
    def handle_comment(self, data):
        self.comments.append(data)
    def close(self):
        super().close()
        verify(len(self.stack)==1, "unclosed HTML")

plan = (ROOT/"PLAN.md").read_text(encoding="utf-8")
episodes = {}
for line in plan.splitlines():
    if re.match(r"^\| \d{3} \|", line):
        parts = [s.strip() for s in line.strip("|").split("|")]
        if len(parts)==8:
            no, title, subtitle, *_, filename = parts
            episodes[no]=(filename,f"【TOGAF】{title}｜{subtitle}【{no}】")
verify(len(episodes)==60,"PLAN series")
los = read("docs/syllabus-mapping.csv")
lo_ids = {r["lo_id"] for r in los}
questions = read("docs/question-ledger.csv")
verify(len(questions)==222, "question count")
ledger = {r["question_id"]:r for r in questions}
verify(len(ledger)==len(questions),"question key duplicates")
glossary=read("docs/glossary.csv")
verify(len(glossary)>0 and len({r["english"].casefold() for r in glossary})==len(glossary), "glossary duplicate English names")
for r in glossary:
    verify(r["preferred_ja"] and r["definition_ja"] and r["source_or_klp"] and r["first_episode"] in episodes, f"glossary incomplete: {r['english']}")
    verify(set(r["related_lo"].split(";"))<=lo_ids, f"glossary LO: {r['english']}")
    verify(r["verification"] in {"overview_checked","klp_pending","klp_verified"},"glossary verification")
subitems=read("docs/syllabus-subitems.csv")
verify({r["term"] for r in subitems if r["parent_lo"]=="F2.1"}<={r["english"] for r in glossary},"missing F2.1 glossary term")
case_ids={r["id"] for p in (ROOT/"data").glob("*.csv") for r in read(p.relative_to(ROOT))}
posts=sorted((ROOT/"blog/posts").glob("*.html"))
verify(posts, "no drafts")
if args.require_all:
    verify(len(posts)==60,"not all 60 drafts exist")
ids_by_path={}
published_episodes=set()
total_q=0
for p in posts:
    n=p.name[:3]
    verify(n in episodes and n not in published_episodes, f"unexpected episode: {p.name}")
    published_episodes.add(n)
    expected_name,title=episodes[n]
    verify(p.name==expected_name,f"filename mismatch: {p.name}")
    text=p.read_text(encoding="utf-8")
    verify(text.lstrip().startswith("<!--") and "{{" not in text, f"placeholder/metadata: {p.name}")
    parser=FragmentParser()
    parser.feed(text); parser.close()
    meta=dict(line.split(": ",1) for line in parser.comments[0].strip().splitlines() if ": " in line)
    required={"Title","Filename","Permalink","Description","Labels","Episode","Status","LO","Data","Eyecatch","Icon status","Review status"}
    verify(required<=meta.keys(), f"metadata fields: {p.name}")
    verify(meta["Title"]==title and meta["Filename"]==p.name and meta["Permalink"]==p.stem and meta["Episode"]==n, f"metadata values: {p.name}")
    verify(all(meta[f].strip() for f in required),"empty metadata")
    verify(set(re.findall(r"\b(?:F|P)\d+\.\d+\b",meta["LO"]))<=lo_ids,"invalid metadata LO")
    verify(set(filter(None,re.split(r";\s*",meta["Data"])))<=case_ids,f"data IDs: {p.name}")
    declared_data_ids=set(filter(None,re.split(r";\s*",meta["Data"])))
    case_ref_pattern=r"(?<![A-Z0-9])(?:"+"|".join(map(re.escape,sorted(case_ids,key=len,reverse=True)))+r")(?![A-Z0-9])"
    body_data_ids=set(re.findall(case_ref_pattern,text.split("-->",1)[1]))
    verify(body_data_ids<=declared_data_ids,f"case IDs used in article body missing from Data metadata: {p.name}: {sorted(body_data_ids-declared_data_ids)}")
    wrappers=[x for x in parser.root.children if isinstance(x,Node)]
    verify(len(wrappers)==1 and wrappers[0].has("togaf-series-article"),"article wrapper")
    root=wrappers[0]; nodes=list(root.nodes())
    verify(not any(x.tag in {"html","head","body","h1","script","iframe","style","link","object","embed"} for x in nodes),"forbidden HTML tag")
    verify(not any(k.lower().startswith("on") for x in nodes for k in x.attrs),"inline JS")
    for x in nodes:
        for attr in ("src","href"):
            verify(not (x.attrs.get(attr) or "").strip().lower().startswith("javascript:"),"javascript URL")
    ids=[x.attrs["id"] for x in nodes if "id" in x.attrs]
    verify(len(ids)==len(set(ids)),f"duplicate HTML IDs: {p.name}")
    rel=str(p.relative_to(ROOT));ids_by_path[rel]=set(ids)
    h2_ids=[x.attrs.get("id") for x in nodes if x.tag=="h2"]
    normal=n not in {"058","059"}
    if normal:
        verify(h2_ids==["story","dialogue","explanation","practice","quiz","recap","sources"],f"heading structure: {p.name}")
        verify({"concept-1","concept-2","concept-3"}<=set(ids),"three concept anchors required")
    chars=len(re.sub(r"\s+","",root.text(("sources",))))
    if normal: verify(3000<=chars<=6000,f"visible text length {chars}: {p.name}")
    for line in (x for x in nodes if x.has("dialogue-line")):
        verify(any(x.has("dialogue-speaker") and x.text().strip() for x in line.nodes()),"missing speaker")
        verify(len([x for x in line.nodes() if x.has("dialogue-avatar") and x.attrs.get("aria-hidden")=="true"])==1,"avatar")
        verify(any(x.has("dialogue-message") and x.text().strip() for x in line.nodes()),"missing dialogue")
    for table in (x for x in nodes if x.tag=="table"):
        verify(any(x.tag=="caption" for x in table.nodes()),"missing table caption")
        verify(all(x.attrs.get("scope") in {"row","col","rowgroup","colgroup"} for x in table.nodes() if x.tag=="th"),"missing table header scope")
        verify(any(x.has("table-scroll") and table in list(x.nodes()) for x in nodes),f"table must have a local mobile-scroll wrapper: {p.name}")
    for source_list in (x for x in nodes if x.has("source-list")):
        verify(source_list.tag in {"ul","ol"},f"source list must be ul/ol: {p.name}")
        verify(any(ch.tag=="li" for ch in source_list.children if isinstance(ch,Node)),f"empty source list: {p.name}")
    for li in (x for x in nodes if x.tag=="li"):
        verify(not any(ch.tag=="li" for ch in li.children if isinstance(ch,Node)),f"invalid direct li nesting: {p.name}")
    for img in (x for x in nodes if x.tag=="img"):
        verify("alt" in img.attrs and img.attrs.get("src","").startswith("https://"),"image alt/src")
        verify(meta["Eyecatch"].lower()!="pending" or img.has("dialogue-avatar"),"image pending")
    blocks=[x for x in nodes if x.has("quiz-question")]
    count=40 if n=="058" else 8 if n=="059" else 3
    verify(len(blocks)==count, f"question count: {p.name}")
    lengths=[]
    for i,q in enumerate(blocks,1):
        ident=f"TOGAF-{n}-Q{i:02}"
        verify(q.attrs.get("id")==ident and ident in ledger,f"question ID {ident}")
        qrow=ledger[ident]
        verify(qrow["status"] in {"drafted","reviewed","verified"} and qrow["evidence"] and qrow["explanation_ref"],f"question evidence: {ident}")
        lists=[x for x in q.nodes() if x.has("quiz-options") or x.has("quiz-reasons")]
        verify(len(lists)==2 and all(x.tag=="ol" and x.attrs.get("type")=="A" for x in lists), f"quiz lists {ident}")
        verify(all(len([x for x in node.children if isinstance(x,Node) and x.tag=="li" and x.text().strip()])==4 for node in lists), f"four choices/reasons: {ident}")
        answer=[x for x in q.nodes() if x.tag=="details" and x.has("quiz-answer")]
        verify(len(answer)==1 and any(x.tag=="summary" for x in answer[0].nodes()),f"answer block {ident}")
        if n!="059":
            a=answer[0].attrs.get("data-correct")
            verify(a in {"A","B","C","D"} and a==qrow["correct"] and f"正答：{a}" in answer[0].text(),f"answer mismatch: {ident}")
            sizes=[len(re.sub(r"\s+","",x.text())) for x in lists[0].children if isinstance(x,Node) and x.tag=="li"]
            lengths.append(sizes[ord(a)-65]==max(sizes) and sizes.count(max(sizes))==1)
        else:
            scores=answer[0].attrs.get("data-scores","")
            vals=dict(re.findall(r"([A-D]):([0-5])",scores))
            verify(len(vals)==4 and sorted(vals.values())==["0","1","3","5"] and scores==qrow["correct"],f"gradient scores: {ident}")
    total_q+=count
    print(f"PASS {p.name}: {chars} chars, {count} questions, answer-only longest {sum(lengths)}/{len(lengths)}")
for r in questions:
    verify(r["status"]!="planned" if r["episode"] in published_episodes else r["status"]=="planned",f"question/article status: {r['question_id']}")
    if r["status"]=="planned":
        verify(not r["correct"] and not r["evidence"] and not r["explanation_ref"],"planned question has answers")
def check_evidence(text, label):
    # HTML IDs may contain dots (the syllabus uses IDs such as F1.1).
    for path, anchor in re.findall(r"(blog/posts/[^\s;#]+\.html)#([\w.-]+)",text):
        verify(path in ids_by_path and anchor in ids_by_path[path], f"missing anchor {label}: {path}#{anchor}")
for r in los:
    if r["status"]!="planned":
        verify(r["primary_episode"] in published_episodes and r["actual_evidence"],f"LO without draft: {r['lo_id']}")
    check_evidence(r["actual_evidence"],r["lo_id"])
for r in questions:
    check_evidence(r["evidence"]+";"+r["explanation_ref"],r["question_id"])
print(f"PASS: {len(posts)}/60 articles; {total_q}/222 drafted questions; {len(glossary)} glossary terms; metadata, anchor links and HTML structure checked.")
print("NOTE: structural validation does not establish article technical accuracy or official KLP coverage; the actual Blogger theme remains unverified.")
