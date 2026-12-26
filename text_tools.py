"""Text normalization and extraction helpers (standard library only)."""
import re
import sys
from collections import Counter

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
URL_RE = re.compile(r"https?://[^\s<>\"']+")

def normalize_whitespace(text):
    return " ".join(text.split())

def slugify(text):
    text = normalize_whitespace(text).lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")

def extract_emails(text):
    return sorted(set(EMAIL_RE.findall(text)))

def extract_urls(text):
    return sorted(set(u.rstrip('.,)') for u in URL_RE.findall(text)))

def word_frequency(text, top=10):
    words = re.findall(r"[a-z0-9']+", text.lower())
    return Counter(words).most_common(top)

def dedupe_lines(text, case_sensitive=False):
    seen, out = set(), []
    for line in text.splitlines():
        key = line.strip() if case_sensitive else line.strip().lower()
        if key and key not in seen:
            seen.add(key)
            out.append(line.strip())
    return out

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "slug":
        print(slugify(" ".join(sys.argv[2:])))
    elif len(sys.argv) >= 3 and sys.argv[1] == "emails":
        print("\n".join(extract_emails(" ".join(sys.argv[2:]))))
    else:
        print('Usage: python text_tools.py slug "Some Title" | emails "text"')
