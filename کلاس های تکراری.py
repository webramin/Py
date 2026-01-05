import re
from pathlib import Path

def extract_classes(css_text):
    # گرفتن تمام selector ها
    selectors = re.findall(r'([^{]+){', css_text)
    classes = set()

    for selector in selectors:
        parts = selector.split(',')
        for part in parts:
            part = part.strip()
            found = re.findall(r'\.([a-zA-Z0-9_-]+)', part)
            classes.update(found)

    return classes


bootstrap_css = Path("bootstrap.css").read_text(encoding="utf-8", errors="ignore")
style_css = Path("style.css").read_text(encoding="utf-8", errors="ignore")

bootstrap_classes = extract_classes(bootstrap_css)
style_classes = extract_classes(style_css)

# تکراری دقیق
exact_duplicates = bootstrap_classes & style_classes

# شباهت اسمی
similar_names = {
    s: [b for b in bootstrap_classes if b.startswith(s) or s.startswith(b)]
    for s in style_classes
    if any(b.startswith(s) or s.startswith(b) for b in bootstrap_classes)
}

print("=== کلاس‌های تکراری دقیق ===")
for c in sorted(exact_duplicates):
    print(f".{c}")

print("\n=== شباهت اسمی (خطر تداخل) ===")
for k, v in similar_names.items():
    if k not in exact_duplicates:
        print(f".{k}  -->  {', '.join('.'+x for x in v)}")
