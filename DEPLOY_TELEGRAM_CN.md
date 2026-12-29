# 简体中文 AI 资讯 Telegram 频道：快速部署

本仓库已配置为每天自动生成 **简体中文 AI 新闻日报**，发布到 GitHub Pages，并推送到 Telegram 频道。按下面 4 步即可完成。

默认模型是 DeepSeek（`deepseek-v4-flash`，密钥名 `DEEPSEEK_API_KEY`）。也可以只添加 Gemini / Groq / OpenAI 等密钥，工作流会自动选用；或用仓库 Variables 指定任意 OpenAI 兼容接口。详见文末。

## 1. 合并 PR，并打开 Actions 与 Pages

1. 合并本 PR 到 `main`。
2. 打开仓库 **Settings → Actions → General**，允许运行 GitHub Actions（Fork 仓库首次需要手动启用）。
3. 打开 **Settings → Pages**：
   - Source 选 **Deploy from a branch**
   - Branch 选 **`gh-pages`**，目录选 **`/ (root)`**
4. 归档地址将是：<https://chenchenlike.github.io/Horizon/>

定时任务使用 UTC `0 23 * * *`，即每天 **07:00（北京时间）** 运行。GitHub 调度可能稍有延迟。

## 2. 创建 Telegram 机器人并设为频道管理员

1. 在 Telegram 打开 [@BotFather](https://t.me/BotFather)，发送 `/newbot`，保存返回的 **Bot Token**。
2. 打开你的频道 → **管理员** → 添加该机器人为管理员，并授予 **发布消息** 权限。
3. 记下频道 ID：
   - 公开频道可用 `@your_channel`
   - 或使用 `-100` 开头的数字 ID

## 3. 添加 GitHub Secrets

打开 **Settings → Secrets and variables → Actions → New repository secret**，至少添加：

| Secret 名称 | 说明 |
| --- | --- |
| `TELEGRAM_BOT_TOKEN` | BotFather 给出的 Token |
| `TELEGRAM_CHANNEL_ID` | 频道 `@username` 或 `-100...` ID |
| `DEEPSEEK_API_KEY` | DeepSeek API Key（默认方案） |

如果不用 DeepSeek，可改存下面任意一个密钥（无需改代码）：

- `GOOGLE_API_KEY`：Gemini。默认主模型 `gemini-3.5-flash-lite`，额度用尽时自动回退到 `gemini-3.1-flash-lite`，更适合 Google AI Studio 免费档
- `GROQ_API_KEY`：Groq（OpenAI 兼容接口）
- `OPENAI_API_KEY`：OpenAI
- `LLM_API_KEY`：任意 OpenAI 兼容服务的 Key，同时设置 Variables：`HORIZON_AI_PROVIDER=openai`、`HORIZON_AI_BASE_URL`、`HORIZON_AI_MODEL`、`HORIZON_AI_API_KEY_ENV=LLM_API_KEY`

未配置 Telegram Secrets 时，日报仍会生成并发布到 Pages，推送步骤会跳过且工作流保持成功。

## 4. 手动跑一次，确认频道收到首条消息

1. 打开 **Actions → Daily Horizon Summary → Run workflow**。
2. 等待任务完成。
3. 到 Telegram 频道确认收到当日中文简报；也可打开 Pages 归档核对全文。

之后每天会自动运行。需要补发时，再次点击 **Run workflow** 即可。
