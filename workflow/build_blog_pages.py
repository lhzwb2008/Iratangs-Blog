#!/usr/bin/env python3
"""Build static blog HTML and sync to lhzwb2008/pages repo."""

from __future__ import annotations

import html
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = ROOT / "output" / "articles"
PAGES_REPO = Path(__file__).resolve().parents[2] / "pages"
BLOG_OUT = PAGES_REPO / "blog"

# —— Iratang 站点品牌 ——
SITE_NAME = "Iratang 智见"
SITE_SLUG = "iratang"
SITE_TAGLINE = "AI × 组织 × 管理 · 一手洞察精选"
SITE_DESC = "由 Iratang 工作流整理全球报道与咨询框架，生成可分享的深度图文。"
SITE_URL = "https://lhzwb2008.github.io/pages/blog/"
GITHUB_REPO = "https://github.com/lhzwb2008/pages"

COMMON_CSS = """
:root {
  --bg: #f4f3f0;
  --paper: #fffefb;
  --ink: #1c1c1e;
  --muted: #6b6b6f;
  --accent: #c45c26;
  --accent-soft: #f5ebe3;
  --line: #e8e4de;
  --header-from: #1a1a2e;
  --header-to: #2d3a5c;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", sans-serif;
  color: var(--ink);
  line-height: 1.75;
  font-size: 17px;
}
.wrap {
  max-width: 720px;
  margin: 0 auto;
  background: var(--paper);
  min-height: 100vh;
  box-shadow: 0 0 40px rgba(0,0,0,.06);
}
/* —— 顶栏品牌 —— */
.site-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 20px;
  border-bottom: 1px solid var(--line);
  background: var(--paper);
  position: sticky;
  top: 0;
  z-index: 10;
}
.site-bar a {
  display: flex;
  align-items: center;
  gap: 12px;
  text-decoration: none;
  color: inherit;
  flex: 1;
  min-width: 0;
}
.brand-mark {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background: linear-gradient(145deg, var(--accent), #e8963a);
  color: #fff;
  font-weight: 800;
  font-size: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  letter-spacing: -0.02em;
}
.brand-text { min-width: 0; }
.brand-name {
  font-size: 16px;
  font-weight: 700;
  line-height: 1.2;
  color: var(--ink);
}
.brand-tag {
  font-size: 12px;
  color: var(--muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.content-pad { padding: 20px 20px 48px; }
.nav-back {
  font-size: 14px;
  margin: 0 0 20px;
}
.nav-back a { color: var(--accent); text-decoration: none; }
.nav-back a:hover { text-decoration: underline; }
h1.title {
  font-size: 22px;
  font-weight: 700;
  line-height: 1.4;
  margin: 0 0 14px;
}
h2.lead {
  font-size: 17px;
  font-weight: 500;
  color: var(--muted);
  margin: 0 0 18px;
  line-height: 1.6;
}
.meta {
  font-size: 13px;
  color: var(--muted);
  margin-bottom: 24px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  align-items: center;
}
.meta-badge {
  background: var(--accent-soft);
  color: var(--accent);
  padding: 2px 10px;
  border-radius: 999px;
  font-weight: 600;
  font-size: 12px;
}
.article-body h2 {
  font-size: 18px;
  font-weight: 700;
  margin: 28px 0 12px;
  padding-left: 12px;
  border-left: 4px solid var(--accent);
}
.article-body h3 { font-size: 16px; font-weight: 600; margin: 20px 0 10px; }
.article-body p { margin: 0 0 1.2em; text-align: justify; }
.article-body img {
  width: 100%;
  height: auto;
  display: block;
  margin: 16px 0;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0,0,0,.08);
}
.article-body table {
  width: 100%;
  border-collapse: collapse;
  font-size: 15px;
  margin: 16px 0;
}
.article-body th, .article-body td {
  border: 1px solid var(--line);
  padding: 10px 8px;
  text-align: left;
}
.article-body th { background: var(--accent-soft); }
.article-body blockquote {
  margin: 16px 0;
  padding: 12px 16px;
  background: var(--accent-soft);
  border-left: 4px solid var(--accent);
  color: #444;
  font-size: 15px;
  border-radius: 0 8px 8px 0;
}
.article-body ul, .article-body ol { margin: 0 0 1.2em; padding-left: 1.4em; }
.article-body li { margin-bottom: 0.35em; }
.article-body strong { color: #111; }
.article-body em { font-style: italic; color: #444; }
.footer, .sources {
  margin-top: 32px;
  padding-top: 20px;
  border-top: 1px solid var(--line);
  font-size: 14px;
  color: var(--muted);
}
.footer a, .sources a { color: var(--accent); word-break: break-all; }
/* —— 首页 —— */
.hero {
  padding: 36px 24px 32px;
  background: linear-gradient(145deg, var(--header-from) 0%, var(--header-to) 55%, #3d4f6f 100%);
  color: #fff;
  text-align: center;
}
.hero-mark {
  width: 56px;
  height: 56px;
  margin: 0 auto 16px;
  border-radius: 14px;
  background: linear-gradient(145deg, var(--accent), #e8963a);
  font-size: 26px;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8px 24px rgba(0,0,0,.25);
}
.hero h1 {
  font-size: 26px;
  margin: 0 0 10px;
  font-weight: 700;
  letter-spacing: 0.02em;
}
.hero .tagline {
  font-size: 15px;
  opacity: 0.92;
  margin: 0 0 8px;
}
.hero .desc {
  font-size: 13px;
  opacity: 0.72;
  max-width: 420px;
  margin: 0 auto;
  line-height: 1.6;
}
.section-label {
  font-size: 12px;
  font-weight: 600;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 20px 20px 8px;
}
.card-list { list-style: none; padding: 0 12px 12px; margin: 0; }
.card {
  display: block;
  padding: 18px 16px;
  margin-bottom: 10px;
  border: 1px solid var(--line);
  border-radius: 12px;
  text-decoration: none;
  color: inherit;
  background: #fff;
  transition: border-color .2s, box-shadow .2s, transform .15s;
}
.card:hover {
  border-color: var(--accent);
  box-shadow: 0 6px 20px rgba(196, 92, 38, .12);
  transform: translateY(-1px);
}
.card:hover .card-title { color: var(--accent); }
.card-title {
  font-size: 17px;
  font-weight: 600;
  margin: 0 0 8px;
  line-height: 1.45;
  transition: color .2s;
}
.card-desc { font-size: 14px; color: var(--muted); margin: 0; line-height: 1.5; }
.card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 10px;
  font-size: 12px;
  color: #aaa;
}
.card-read { color: var(--accent); font-weight: 600; }
.site-footer {
  text-align: center;
  padding: 24px 20px 32px;
  font-size: 13px;
  color: var(--muted);
  border-top: 1px solid var(--line);
  margin-top: 8px;
}
.site-footer a { color: var(--accent); }
"""

ARTICLE_SPECS = [
    {
        "slug": "meta-ai-reorg",
        "dir": "2026-06-02-meta-ai-reorg",
        "date": "2026-06-02",
        "title": "狠！Meta 5月大重组：裁8000、强转7000进AI战队",
        "lead": "AI 时代下，大厂组织到底在赌什么？不是多买几张 GPU，而是把「人」重新编排成 Agent 工厂的燃料。",
        "desc": "Reuters 等报道：裁员、冻编、强制转岗与千亿级 AI capex 同时发生。",
        "tag": "大厂动态",
        "images": ["cover.png", "inline-org-shift.png"],
    },
    {
        "slug": "nvidia-salaries",
        "dir": "2026-06-02-nvidia-salaries",
        "date": "2026-06-02",
        "title": "豪！英伟达AI人才薪酬曝光：顶尖算法工程师底薪最高47万美元",
        "lead": "AI时代下公司到底靠什么维持领先？除了算力、芯片和客户，更关键的可能是人。",
        "desc": "Business Insider 梳理 H-1B 数据：高薪岗位与海外人才招聘逆势加码。",
        "tag": "人才薪酬",
        "images": ["cover.png"],
    },
    {
        "slug": "mckinsey-agentic",
        "dir": "2026-06-02-mckinsey-agentic",
        "date": "2026-06-02",
        "title": "重磅｜麦肯锡「智能体组织」：2～5人可监督50～100个AI Agent",
        "lead": "组织范式第三次洗牌——比拼的不是模型，而是你怎么编排「人+Agent」。",
        "desc": "五支柱框架与早期银行、保险、汽车实践信号解读。",
        "tag": "框架拆解",
        "images": ["cover.png"],
    },
]


def site_bar_html(link_home: bool = True) -> str:
    home = f'<a href="../index.html">' if link_home else '<a href="index.html">'
    name = html.escape(SITE_NAME)
    tag = html.escape(SITE_TAGLINE)
    return f"""
    <header class="site-bar">
      {home}
        <span class="brand-mark">I</span>
        <span class="brand-text">
          <span class="brand-name">{name}</span>
          <span class="brand-tag">{tag}</span>
        </span>
      </a>
    </header>"""


def load_body_html(slug: str) -> str:
    path = Path(__file__).parent / "article_bodies" / f"{slug}.html"
    return path.read_text(encoding="utf-8")


def render_article(spec: dict, body_html: str) -> str:
    title = html.escape(spec["title"])
    lead = html.escape(spec["lead"])
    date = spec["date"]
    slug = spec["slug"]
    tag = html.escape(spec.get("tag", "洞察"))
    site = html.escape(SITE_NAME)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="author" content="Iratang" />
  <title>{title} · {site}</title>
  <style>{COMMON_CSS}</style>
</head>
<body>
  <div class="wrap">
{site_bar_html(link_home=True)}
    <div class="content-pad">
      <p class="nav-back"><a href="../index.html">← 返回全部图文</a></p>
      <h1 class="title">{title}</h1>
      <h2 class="lead">{lead}</h2>
      <p class="meta">
        <span class="meta-badge">{tag}</span>
        <span>{site}</span>
        <span>{date}</span>
      </p>
      <div class="article-body">
{body_html}
      </div>
      <div class="footer">
        <p>本文由 <strong>Iratang</strong> AI 工作流整理生成，发布前请核对原文数据。</p>
        <p><a href="{GITHUB_REPO}/tree/main/blog/{slug}">在 GitHub 查看源码</a></p>
      </div>
    </div>
  </div>
</body>
</html>
"""


def render_index(specs: list[dict]) -> str:
    cards = []
    for s in specs:
        tag = html.escape(s.get("tag", ""))
        cards.append(
            f"""    <li>
      <a class="card" href="{html.escape(s['slug'])}/index.html">
        <p class="card-title">{html.escape(s['title'])}</p>
        <p class="card-desc">{html.escape(s['desc'])}</p>
        <p class="card-meta">
          <span>{tag} · {html.escape(s['date'])}</span>
          <span class="card-read">阅读 →</span>
        </p>
      </a>
    </li>"""
        )
    cards_html = "\n".join(cards)
    site = html.escape(SITE_NAME)
    tagline = html.escape(SITE_TAGLINE)
    desc = html.escape(SITE_DESC)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="{desc}" />
  <meta name="author" content="Iratang" />
  <title>{site} · AI 与管理洞察</title>
  <style>{COMMON_CSS}</style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div class="hero-mark">I</div>
      <h1>{site}</h1>
      <p class="tagline">{tagline}</p>
      <p class="desc">{desc}</p>
    </header>
    <p class="section-label">最新图文</p>
    <ul class="card-list">
{cards_html}
    </ul>
    <footer class="site-footer">
      <p>Powered by <strong>Iratang</strong> · <a href="{GITHUB_REPO}">GitHub</a></p>
      <p style="margin-top:8px;opacity:.8">分享本页：{html.escape(SITE_URL)}</p>
    </footer>
  </div>
</body>
</html>
"""


def main() -> None:
    if not PAGES_REPO.is_dir():
        raise SystemExit(f"Pages repo not found: {PAGES_REPO}")

    if BLOG_OUT.exists():
        shutil.rmtree(BLOG_OUT)
    BLOG_OUT.mkdir(parents=True)

    for spec in ARTICLE_SPECS:
        src = ARTICLES / spec["dir"]
        dest = BLOG_OUT / spec["slug"]
        dest.mkdir(parents=True)
        body = load_body_html(spec["slug"])
        (dest / "index.html").write_text(render_article(spec, body), encoding="utf-8")
        for img in spec["images"]:
            shutil.copy2(src / img, dest / img)
        print(f"built {dest.relative_to(PAGES_REPO)}")

    (BLOG_OUT / "index.html").write_text(render_index(ARTICLE_SPECS), encoding="utf-8")
    readme = f"""# {SITE_NAME}

GitHub Pages：**{SITE_URL}**

由 **Iratang** 工作流自动生成与管理洞察图文。

## 重新部署

```bash
python3 workflow/build_blog_pages.py
cd ../pages && git add blog blog.html && git commit -m "update Iratang blog" && git push
```
"""
    (BLOG_OUT / "README.md").write_text(readme, encoding="utf-8")
    print(f"built blog/index.html -> {SITE_URL}")


if __name__ == "__main__":
    main()
