"""Print the CHANGELOG.md section for a version (the release notes), or fail if there is none.
   python3 tools/release/notes.py 1.0.0"""
import os, re, sys
ver = sys.argv[1].lstrip('v')
text = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CHANGELOG.md')).read()
m = re.search(rf'^## {re.escape(ver)}\b.*?$\n(.*?)(?=^## |\Z)', text, re.M | re.S)
if not m or not m.group(1).strip():
    sys.exit(f'CHANGELOG.md has no section "## {ver} – <date>": add one before tagging v{ver}')
print(m.group(1).strip())
