"""Build a local browser preview from a Blogger fragment and shared CSS."""
import argparse
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument("episode")
ap.add_argument("--output",required=True,type=Path)
args=ap.parse_args()
matches=list((ROOT/"blog/posts").glob(f"{args.episode}-togaf-*.html"))
if len(matches)!=1:
    ap.error("Specify a unique three-digit episode (e.g. 001)")
content=matches[0].read_text(encoding="utf-8")
css=(ROOT/"blog/css/blogger-dialogue.css").read_text(encoding="utf-8")
title=next(x.removeprefix("Title: ").strip() for x in content.splitlines() if x.startswith("Title: "))
args.output.write_text(f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><style>
body {{ margin: 0; font-family: system-ui, sans-serif; background: white; color: #202b38; }}
main {{ max-width: 800px; margin: auto; padding: 16px; box-sizing: border-box; }}
h1 {{ line-height: 1.45; font-size: 1.65rem; overflow-wrap: anywhere; }}
{css}
</style></head><body><main><h1>{escape(title)}</h1>{content}</main></body></html>
""",encoding="utf-8")
print(args.output)
