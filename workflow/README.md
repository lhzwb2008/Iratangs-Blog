# AI 图文工作流

## 环境

```bash
cp .env.example .env
# 编辑 .env 填入 AIHUBMIX_API_KEY
```

## 生成封面

```bash
python3 workflow/generate_image.py \
  "Professional WeChat cover, AI organization theme, blue orange, no text" \
  output/images/cover.png
```

## 推荐流水线

1. **监控** `config/sources.json` 中 P0 来源（RSS/API/定时抓取）
2. **抽取** 标题、数字、链接、关键引语
3. **撰稿** 按 `docs/account-analysis.md` 四类模板生成 Markdown
4. **配图** `workflow/generate_image.py`
5. **审核** 人工核对原文与合规

示例成稿：`output/sample-article.md`
