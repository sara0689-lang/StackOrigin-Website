import glob, re, shutil, os
fixed = 0
for p in sorted(glob.glob("*.html")):
    s = open(p, encoding="utf-8").read()
    # only pages whose script needs the page-title element (the industry pages)
    if "getElementById('page-title')" not in s and 'getElementById("page-title")' not in s:
        continue
    # skip if already fixed
    if re.search(r'<title[^>]*\bid\s*=\s*["\']page-title["\']', s, re.I):
        continue
    s2 = re.sub(r'<title(\s|>)', r'<title id="page-title"\1', s, count=1)
    if s2 != s:
        bak = p + ".bak"
        if not os.path.exists(bak):
            shutil.copy2(p, bak)
        open(p, "w", encoding="utf-8").write(s2)
        print("fixed " + p)
        fixed += 1
print("\nDone. %d page(s) fixed." % fixed)
if fixed:
    print("Backups saved as <page>.html.bak")
