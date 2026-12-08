"""Export local report history as escaped HTML or JSON."""
import argparse
import html
import json
from pathlib import Path
from .storage import ReportStore

def render_html(reports):
    data=html.escape(json.dumps(reports,indent=2,ensure_ascii=False))
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>GHOSTBYTE report</title><h1>GHOSTBYTE assessment history</h1><p>Experimental results; not proof of security.</p><pre>'+data+'</pre></html>'

def main():
    p=argparse.ArgumentParser()
    p.add_argument("database")
    p.add_argument("output")
    p.add_argument("--format",choices=["html","json"],default="html")
    a=p.parse_args()
    reports=ReportStore(a.database).list()
    content=render_html(reports) if a.format=="html" else json.dumps(reports,indent=2)
    with Path(a.output).open("x",encoding="utf-8") as f: f.write(content)

if __name__=="__main__": main()
