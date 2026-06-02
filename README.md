# Iratangs Blog — AI 公众号图文工作流

模仿 [AI组织进化论](https://mp.weixin.qq.com/s/9LhRJKFHbdzq8nU8z-hPrA) 的选题与写法，从一手来源自动生成 Markdown 图文草稿。

## 文档

- [账号内容画像与来源分析](docs/account-analysis.md)
- [来源索引（JSON）](config/sources.json)
- [示例文章（麦肯锡框架）](output/sample-article.md)
- [**完整图文（Meta 重组 · 含封面）**](output/articles/2026-06-02-meta-ai-reorg/article.md) · [浏览器预览](output/articles/2026-06-02-meta-ai-reorg/preview.html)

## 快速开始

```bash
cp .env.example .env
python3 workflow/generate_image.py "your prompt" output/images/cover.png
```

## 部署到 GitHub Pages

已部署至 [lhzwb2008/pages](https://github.com/lhzwb2008/pages)：

- **Iratang 智见（图文列表）**：https://lhzwb2008.github.io/pages/blog/
- **短链跳转**：https://lhzwb2008.github.io/pages/blog.html

重新构建并推送：

```bash
python3 workflow/build_blog_pages.py
cd ../pages && git add blog && git commit -m "update blog articles" && git push
```

## 安全说明

请勿将 `.env` 提交到 Git。若 API Key 曾在聊天中暴露，建议在服务商后台轮换。
