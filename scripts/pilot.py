from pathlib import Path
import json
from html import escape
ROOT=Path(__file__).resolve().parents[1]
def render(item):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>'+escape(item['subject'])+'</title></head><body><p><strong>SYNTHETIC DRAFT — NOT FOR CUSTOMER USE</strong></p><h1>'+escape(item['subject'])+'</h1><p>'+escape(item['body'])+'</p><p>'+escape(item['next_step'])+'</p></body></html>'
def main():
    items=json.loads((ROOT/'communications/intents.json').read_text())
    out=ROOT/'outputs'; out.mkdir(exist_ok=True)
    for item in items:
        (out/(item['id']+'.html')).write_text(render(item),encoding='utf-8')
    print(f'Generated {len(items)} synthetic HTML drafts; human review required.')
if __name__=='__main__': main()
