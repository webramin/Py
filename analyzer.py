import re
from pathlib import Path
from itertools import combinations

def extract_classes(css_text):
    selectors = re.findall(r'([^{]+){', css_text)
    classes = set()

    for selector in selectors:
        for part in selector.split(','):
            found = re.findall(r'\.([a-zA-Z0-9_-]+)', part.strip())
            classes.update(found)

    return classes


# مسیر فایل‌ها (هرچی خواستی اضافه کن)
css_files = [
    Path("css/file1.css"),
    Path("css/file2.css"),
    Path("css/file3.css"),
]

css_data = {}

for path in css_files:
    css_data[path.name] = extract_classes(
        path.read_text(encoding="utf-8", errors="ignore")
    )


print("\n=== تکرار دقیق بین فایل‌ها ===")
for (f1, c1), (f2, c2) in combinations(css_data.items(), 2):
    dup = c1 & c2
    if dup:
        print(f"\n{f1}  <-->  {f2}")
        for cls in sorted(dup):
            print(f"  .{cls}")


print("\n=== شباهت اسمی (ریسک تداخل) ===")
for (f1, c1), (f2, c2) in combinations(css_data.items(), 2):
    print(f"\n{f1}  <-->  {f2}")
    for cls1 in c1:
        similar = [cls2 for cls2 in c2 if cls1 != cls2 and (cls1.startswith(cls2) or cls2.startswith(cls1))]
        if similar:
            print(f"  .{cls1}  -->  {', '.join('.'+s for s in similar)}")
