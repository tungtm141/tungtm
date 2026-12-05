#!/usr/bin/env python3
"""Sinh sitemap.xml từ blog/posts.json.

Chạy ở thư mục gốc repo sau khi thêm/sửa bài (đồng thời dựng sẵn danh sách bài trong index.html và blog/index.html):
    python3 _scripts/build-sitemap.py

- Bài có "draft": true bị bỏ qua.
- lastmod của bài = "lastmod" trong posts.json (chỉ dùng cho sitemap, không hiển thị trên trang).
- lastmod của /blog/ = lastmod mới nhất.
- Trang chủ lấy lastmod = lastmod mới nhất (trang chủ có mục chủ đề).
- Không đưa vào: /about-me, /chatbot-demo, blog/_mau-bai-viet (đều noindex).
"""
import json
import pathlib
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://truongmanhtung.com"

posts = json.loads((ROOT / "blog" / "posts.json").read_text(encoding="utf-8"))
posts = [p for p in posts if not p.get("draft")]
posts.sort(key=lambda p: p["lastmod"], reverse=True)

latest = posts[0]["lastmod"] if posts else None

entries = [(f"{BASE}/", latest), (f"{BASE}/blog/", latest)]
entries += [(f"{BASE}/blog/{p['slug']}/", p["lastmod"]) for p in posts]

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for loc, lastmod in entries:
    lines.append("  <url>")
    lines.append(f"    <loc>{escape(loc)}</loc>")
    if lastmod:
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
    lines.append("  </url>")
lines.append("</urlset>")

(ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"sitemap.xml: {len(entries)} URL ({len(posts)} bài blog)")


# ---------------------------------------------------------------------------
# Dựng sẵn danh sách bài (tiếng Việt) vào HTML tĩnh để máy tìm kiếm đọc được
# link bài ngay cả khi không chạy JavaScript. assets/blog.js vẫn vẽ lại như cũ
# (đổi ngôn ngữ, đếm bài); markup dưới đây phải khớp topicCard/topicSection.
# Chủ đề đọc thẳng từ mảng TOPICS trong assets/blog.js (nguồn duy nhất).
# ---------------------------------------------------------------------------
import re
from html import escape as h

js = (ROOT / "assets" / "blog.js").read_text(encoding="utf-8")
TOPICS = [dict(re.findall(r'(\w+):"([^"]*)"', m))
          for m in re.findall(r'\{(k:"[A-Z]".*?)\}', js, re.S)]

by_topic = {}
for p in sorted(posts, key=lambda p: p.get("n", 0)):
    by_topic.setdefault(p["topic"], []).append(p)


def vi(o):
    return o if isinstance(o, str) else (o or {}).get("vi") or (o or {}).get("en") or ""


def topic_card(t, items):
    lis = "".join(f'<li><a href="/blog/{p["slug"]}/">{h(vi(p["title"]))}</a></li>' for p in items[:3])
    return (f'<li class="topic-card"><h3>{h(t["vi"])}</h3><p class="topic-desc">{h(t["dvi"])}</p>'
            f'<ul class="topic-links">{lis}</ul><a class="more" href="/blog/#{t["id"]}">Xem cả {len(items)} bài →</a></li>')


def topic_section(t, items):
    rows = ""
    for p in items:
        mins = f'<span>{p["minutes"]} phút đọc</span>' if p.get("minutes") else ""
        summ = vi(p.get("summary"))
        rows += (f'<li><a class="post-card" href="/blog/{p["slug"]}/"><span class="meta"><span class="tag">{h(t["vi"])}</span>{mins}</span>'
                 f'<h3>{h(vi(p["title"]))}</h3>' + (f'<p>{h(summ)}</p>' if summ else "") + '<span class="more">Đọc tiếp</span></a></li>')
    return (f'<section class="topic-block" id="{t["id"]}" tabindex="-1" data-topic="{t["k"]}"><div class="topic-head">'
            f'<h2>{h(t["vi"])} <span class="count">{len(items)}</span></h2><p>{h(t["dvi"])}</p></div><ul class="post-list">{rows}</ul></section>')


active = [t for t in TOPICS if by_topic.get(t["k"])]
grid = "".join(topic_card(t, by_topic[t["k"]]) for t in active)
nav = '<nav class="topic-nav" aria-label="Chủ đề">' + "".join(
    f'<a href="#{t["id"]}" data-topic="{t["k"]}"><span>{h(t["vi"])}</span><span class="count">{len(by_topic[t["k"]])}</span></a>'
    for t in active) + "</nav>"
listing = nav + "".join(topic_section(t, by_topic[t["k"]]) for t in active)

MARK = re.compile(r"<!--prerender-->.*?<!--/prerender-->", re.S)
for rel, html in (("index.html", grid), ("blog/index.html", listing)):
    f = ROOT / rel
    s = f.read_text(encoding="utf-8")
    s = MARK.sub(lambda _: f"<!--prerender-->{html}<!--/prerender-->", s)
    # Có bài thì hiện sẵn các khối data-if-posts (JS vẫn bật/tắt như cũ)
    if posts:
        s = re.sub(r"(<[^>]*\bdata-if-posts)\s+hidden", r"\1", s)
    f.write_text(s, encoding="utf-8")
print(f"Đã dựng sẵn danh sách {len(posts)} bài vào index.html và blog/index.html")
