#!/usr/bin/env python3
import re, sys
from pathlib import Path

def check(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    size = len(t.encode("utf-8")) // 1024
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.I|re.S)
    tlen = len(re.sub(r"\s+"," ",title.group(1)).strip()) if title else 0
    desc = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', t, re.I|re.S)
    dlen = len(desc.group(1)) if desc else 0
    canon = 1 if re.search(r'rel=["\']canonical["\']', t, re.I) else 0
    h1 = len(re.findall(r"<h1\b", t, re.I))
    imgs = re.findall(r"<img\b[^>]*>", t, re.I)
    noalt = sum(1 for i in imgs if not re.search(r'\balt\s*=', i, re.I))
    og = 1 if re.search(r'property=["\']og:', t, re.I) else 0
    tw = 1 if re.search(r'name=["\']twitter:', t, re.I) else 0
    ld = 1 if re.search(r'application/ld\+json', t, re.I) else 0
    lang = 1 if re.search(r'<html[^>]*\blang=', t, re.I) else 0
    return size,tlen,dlen,canon,h1,len(imgs),noalt,og,tw,ld,lang

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
files = sorted(p for p in root.glob("*.html") if p.name != "navbar.html")
print(f"{'page':44}{'KB':>6}{'titl':>5}{'desc':>5}{'can':>4}{'h1':>3}{'img':>5}{'noalt':>6}{'og':>3}{'tw':>3}{'ld':>3}{'lang':>5}")
for p in files:
    c = check(p)
    print(f"{p.name:44}{c[0]:>6}{c[1]:>5}{c[2]:>5}{c[3]:>4}{c[4]:>3}{c[5]:>5}{c[6]:>6}{c[7]:>3}{c[8]:>3}{c[9]:>3}{c[10]:>5}")
