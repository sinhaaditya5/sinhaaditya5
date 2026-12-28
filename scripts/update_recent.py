"""Refresh the "Recently updated" list in README.md from public GitHub data."""
import json, os, re, urllib.request

USER = "sinhaaditya5"
req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30",
    headers={"Accept": "application/vnd.github+json"},
)
if token := os.environ.get("GITHUB_TOKEN"):
    req.add_header("Authorization", f"Bearer {token}")
repos = json.load(urllib.request.urlopen(req, timeout=30))

picked = [r for r in repos if not r["fork"] and not r["archived"] and r["name"] != USER and r["description"]][:4]
lines = [f"- [{r['name']}]({r['html_url']}), {r['pushed_at'][:10]}" for r in picked]

text = open("README.md", encoding="utf-8").read()
new = re.sub(
    r"(<!-- recent starts -->\n).*?(<!-- recent ends -->)",
    lambda m: m[1] + "\n".join(lines) + "\n" + m[2], text, flags=re.S,
)
if picked and new != text:
    open("README.md", "w", encoding="utf-8").write(new)
