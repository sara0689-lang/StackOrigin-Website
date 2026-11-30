"""
apply_footer.py - stamp the shared StackOrigin footer onto every HTML page.
Run from the folder with your pages + footer_component.html:
    python3 apply_footer.py --dry-run
    python3 apply_footer.py
    python3 apply_footer.py --recursive
"""
import os, re, sys, shutil

COMPONENT_FILE = "footer_component.html"
INJECTED_RE = re.compile(r"<style>\s*/\* StackOrigin shared footer[\s\S]*?</footer>", re.I)
FOOTER_RE   = re.compile(r"<footer[\s\S]*?</footer>\s*", re.I)


def load_component(folder):
    path = os.path.join(folder, COMPONENT_FILE)
    if not os.path.isfile(path):
        alt = os.path.join(os.path.dirname(os.path.abspath(__file__)), COMPONENT_FILE)
        path = alt if os.path.isfile(alt) else path
    if not os.path.isfile(path):
        sys.exit("ERROR: footer_component.html not found next to the pages or this script.")
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def restamp(html, component):
    html = INJECTED_RE.sub("", html)
    html = FOOTER_RE.sub("", html)
    block = "\n" + component + "\n"
    if re.search(r"</body>", html, re.I):
        html = re.sub(r"\s*</body>", lambda m: block + "</body>", html, count=1, flags=re.I)
    else:
        html = html.rstrip() + block
    return html


def main():
    args = list(sys.argv[1:])
    dry = "--dry-run" in args
    recursive = "--recursive" in args
    folders = [a for a in args if not a.startswith("--")]
    root = folders[0] if folders else "."
    component = load_component(root)

    pages = []
    if recursive:
        for dp, _, files in os.walk(root):
            for fn in files:
                if fn.lower().endswith(".html"):
                    pages.append(os.path.join(dp, fn))
    else:
        for fn in os.listdir(root):
            if fn.lower().endswith(".html"):
                pages.append(os.path.join(root, fn))

    changed = skipped = 0
    for path in sorted(pages):
        if os.path.basename(path) in (COMPONENT_FILE, "navbar.html"):
            continue
        with open(path, encoding="utf-8") as f:
            original = f.read()
        updated = restamp(original, component)
        if updated == original:
            skipped += 1
            continue
        changed += 1
        if dry:
            print("[would update] " + path)
            continue
        bak = path + ".bak"
        if not os.path.exists(bak):
            shutil.copy2(path, bak)
        with open(path, "w", encoding="utf-8") as f:
            f.write(updated)
        print("[updated] " + path)

    verb = "to update" if dry else "updated"
    print("\nDone. %d page(s) %s, %d unchanged." % (changed, verb, skipped))
    if changed and not dry:
        print("Backups saved as <page>.html.bak - delete them once you're happy.")


if __name__ == "__main__":
    main()
