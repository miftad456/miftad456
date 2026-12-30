from pathlib import Path
import re

file = Path("README.md")

if not file.exists():
    raise SystemExit("README.md not found. Open the correct repository first.")

# Keep a backup before modifying anything.
backup = Path("README.md.bak")
backup.write_text(file.read_text(encoding="utf-8"), encoding="utf-8")

content = file.read_text(encoding="utf-8")

# Fix escaped Markdown and HTML characters.
content = re.sub(
    r'\\+([\\`*_{}\[\]()#+.!|>~<\-&:])',
    r'\1',
    content
)

# Fix URLs accidentally converted into Markdown links
# inside HTML src and href attributes.
content = re.sub(
    r'(src|href)="\[(https?://[^\]]+)\]\((https?://[^)]+)\)"',
    r'\1="\3"',
    content
)

# Remove unnecessary trailing backslashes.
content = re.sub(r'\\+\s*$', '', content, flags=re.MULTILINE)

file.write_text(content, encoding="utf-8")

print("README.md successfully repaired!")
print("Backup saved as README.md.bak")
