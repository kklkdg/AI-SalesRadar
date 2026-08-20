# SalesRadar · AI 销售数据问答与分析助手

> 一个**单文件、零构建**的 AI 销售数据分析 Web 应用：上传 Excel/CSV，用自然语言问数，AI 直接基于你的真实明细作答、生成可交互图表与可下载的 Excel/CSV。

---

## 1. 项目简介

**SalesRadar（销售雷达）** 面向「会 Excel、不会编程」的销售运营同学，以及「只要结论和图表」的销售总监。它把繁琐的数据透视、排名、占比、趋势分析变成一句中文提问——

> "上个月华东区销售额是多少？" → 自动算出结果
> "画个柱状图看各产品销售额" → 渲染交互图表
> "把销售员业绩表导出发给我" → 生成可下载的 .xlsx

整个产品是**一个 `salesradar-app.html` 文件**，双击即可在浏览器打开，无需安装、无需后端、无需联网即可进入演示模式。配置 API Key 后，AI 答疑会调用真实的 DeepSeek / 通义千问 / 智谱 GLM / Kimi / OpenAI 等大模型接口。

**核心理念**：不预设答案，而是把**完整数据明细**注入大模型上下文，让它像分析师一样"举一反三"——求和、分组、排名、占比、筛选、对比、趋势、相关性，任意问题都能基于真实数据算出来，且**严禁编造**。

### 项目结构

```
AI-SalesRadar/
├── README.md                 # 项目文档（本文）
├── LICENSE                   # MIT 许可证
├── .gitignore
├── frontend/
│   └── salesradar-app.html   # 前端单文件应用（核心交付物，双击即用）
├── backend/
│   ├── proxy.py              # 本地 CORS 代理（解决浏览器直连大模型被拦截问题）
│   └── requirements.txt      # 后端依赖
└── docs/
    ├── PRD.md                # 产品需求文档
    ├── design-system.html    # UI 设计系统（极简蓝调）
    └── assets/               # 信息架构图、功能架构图等
```

> 前端为**纯静态单文件**，可独立运行；`backend/` 为可选的本地代理，仅在浏览器直连大模型被 CORS 拦截时启用。

---

## 2. 特性列表

### 数据看板（Data Board）
- 📥 **多格式录入**：支持 `.xlsx / .xls / .csv` 上传，基于 SheetJS 真实解析（非 OCR 猜测）
- 🗂 **分类管理**：数据集按分类组织，分类可新建、改名、删除
- 🧠 **智能解析**：自动推断字段类型（数值 / 日期 / 文本），识别主金额列、单价列、数量列
- 📊 **多维度聚合**：对所有维度列（销售员 / 商品 / 区域 / 客户 / 渠道…）做按主金额的完整 Top 排名
- 🔍 **搜索与筛选**：按状态（已解析 / 解析中 / 异常）过滤，关键词搜索数据集
- ⬇️ **导出**：一键导出数据 CSV、导出看板 PDF

### AI 答疑（AI Q&A）
- 💬 **自然语言问数**：用中文提问，AI 基于真实明细作答，附可追溯计算过程
- 🧩 **举一反三**：完整数据注入上下文，任意分析问题都能回答，不被预设问题限制
- 📈 **图表生成**：AI 用 ` ```chart ` 代码块输出规格 → 前端用 ECharts 渲染**柱状图 / 折线图 / 饼图**，支持多系列、悬停明细、缩放、导出图片
- 📑 **表格导出**：AI 用 ` ```table ` 代码块输出规格 → 前端生成**可下载 Excel（.xlsx）/ CSV**，带 UTF-8 BOM（中文不乱码）
- 📝 **周报 / 月报**：一键生成销售周报、月报初稿
- 🕘 **会话管理**：历史对话列表、新建对话、**自动按首问命名**、手动改名、删除

### API 模型设置
- 🔌 **6 大服务商**：DeepSeek（推荐）、通义千问、智谱 GLM、Kimi、OpenAI、自定义（任意 OpenAI 兼容服务）
- 🔐 **安全存储**：API Key 仅存于本机浏览器 `localStorage`，不落日志、不回传服务器
- ✅ **连接自检**：内置「测试连接」，对 401/402/403/404/429 等错误给出中文诊断
- 🌐 **CORS 代理**：支持配置代理 URL，亦可对接自建后端代理（推荐方案）

### 帮助中心
- ❓ 内置 FAQ、使用流程指引、常见问题排查

### 设计系统
- 🎨 **极简蓝调（Apple 变体）**：主色 `#007AFF`，白底卡片、0.5px 细边框、无阴影无渐变、8px 栅格，已沉淀为完整 Design Token，全站一致

---

## 3. 安装步骤

本项目是单文件应用，**不需要 Node、不需要打包、不需要数据库**。

### 方式一：直接打开（最简单）
1. 下载 `salesradar-app.html`
2. 双击用浏览器（Chrome / Edge / 360 极速模式等 Chromium 内核）打开即可
3. 此时为**演示模式**：数据录入、AI 问数、周报生成全流程可用（返回内置示例结果）

### 方式二：接入真实大模型（推荐）
1. 打开页面 → 顶部导航「✦ API 模型设置」
2. 选择服务商（默认 DeepSeek），自动填入模型名与 Base URL
3. 填入你的 API Key（如 `sk-...`）
4. 点击「↻ 测试连接」验证；显示「✓ 连接成功」后点「✓ 保存配置」
5. 回到「AI 答疑」提问，即调用真实模型

### 方式三：本地起一个静态服务器（可选）
若想用 `http://` 协议而非 `file://`（部分浏览器对 `file://` 的 `fetch` / localStorage 限制更严）：

```bash
# 任选其一，在项目目录执行
python -m http.server 8080
# 或
npx serve .
```

然后访问 `http://localhost:8080/salesradar-app.html`。

### 关于 CORS（重要）
浏览器直接调用 `api.deepseek.com` 等会被 **CORS 拦截**（公网代理默认只支持 GET 且会剥除 Authorization 头，无法转发 POST+Bearer）。

✅ **推荐方案**：部署一个本地后端代理（FastAPI / Express 几行代码），由后端转发到大模型，前端只调本机后端。配置「代理 URL」填你的本地代理地址即可。

---

## 4. 代码示例

### 4.1 让 AI 生成图表与表格（前端约定格式）

AI 在回答里用 fenced code block 输出规格，**字符串必须用双引号**：

````markdown
各产品销售额排名如下，同时附交互图表与 Excel：

```chart
type: bar
title: 各产品销售额
x: ["智能手机","笔记本电脑","平板电脑","智能手表","无线耳机"]
data: [91977,51992,43485,38974,30549]
unit: 元
```

```table
title: 销售员业绩表
format: xlsx
columns: 销售员,销售额,占比
data:
李强,91977,33.4%
王芳,51992,18.9%
张伟,43485,15.8%
```

**结论**：智能手机销售额最高 ¥91,977，占比 33.4%。
````

前端解析后：用 ECharts 渲染可交互柱状图；用 SheetJS 生成 `.xlsx` 并提供下载按钮。

### 4.2 真实调用大模型的请求（OpenAI 兼容协议）

核心逻辑：`buildApiUrl()` 拼接地址（含可选代理），`realAsk()` 注入数据上下文并发起请求。

```javascript
// 拼接最终请求地址（支持 CORS 代理）
function buildApiUrl(path){
  const s = getSettings();
  const base = (s.base || '').replace(/\/+$/,'');
  const url  = base + path;                 // 如 https://api.deepseek.com/v1/chat/completions
  if(!s.proxy) return url;
  // 已知代理自动适配 ?url= 格式；自定义代理原样拼接编码后的目标 URL
  const p = s.proxy.replace(/\/+$/,'');
  return p.includes('?') ? p + encodeURIComponent(url)
                         : p + '?url=' + encodeURIComponent(url);
}

// 调用大模型
const resp = await fetch(buildApiUrl('/chat/completions'), {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer ' + s.key
  },
  body: JSON.stringify({
    model: s.model,
    messages: [
      { role: 'system', content: sysContent },   // 含【完整明细】+【字段字典】+【计算铁律】
      { role: 'user',   content: q }
    ],
    stream: false
  })
});
const data = await resp.json();
const answer = data.choices?.[0]?.message?.content || '';
```

### 4.3 数据注入 System Prompt（让 AI"举一反三"而非背答案）

`buildDataContext()` 把整张表逐行转为权威数据源喂给模型：

```javascript
function buildDataContext(id){
  const d = dataCache[id]; if(!d || !d.summary) return '';
  const s = d.summary;
  const L = [];
  L.push('【当前数据集】' + d.title);
  L.push('规模: ' + s.totalRows + ' 行 × ' + s.totalCols + ' 列');
  L.push('字段字典: ' + s.headers.map(h => h + '[' + (s.dict?.[h]||'') + ']').join('、'));
  // —— 关键：注入逐行完整明细（最多 200 行），AI 可对任意字段自行计算 ——
  L.push('【完整数据明细】');
  L.push('| ' + s.headers.join(' | ') + ' |');
  s.rows.slice(0, 200).forEach(r => L.push('| ' + s.headers.map(h => r[h]).join(' | ') + ' |'));
  // 速查表（各数值列×各维度冠军）作为常见 Top 问题的参考
  // ...
  return L.join('\n');
}
```

### 4.4 本地代理后端（解决 CORS，推荐）

完整实现见仓库 `backend/proxy.py`（FastAPI 通用透传，支持任意 `/v1/*` 路径，已开启 CORS）：

```bash
cd backend
pip install -r requirements.txt
uvicorn proxy:app --host 0.0.0.0 --port 8000
# 健康检查：访问 http://127.0.0.1:8000/health
```

然后在前端「API 模型设置 → 代理 URL」填 `http://127.0.0.1:8000/v1/chat/completions`。
也可通过环境变量自定义上游：`SR_UPSTREAM_BASE=https://api.moonshot.cn/v1 uvicorn proxy:app --port 8000`。

---

## 5. 配置说明

所有配置存于浏览器 `localStorage`（键名前缀 `sr_`），刷新不丢失、不上传服务器。

| 配置项 | 说明 | 示例 |
|---|---|---|
| 模型服务商 | 6 选 1（含"自定义"） | `deepseek` |
| 模型名称 | 对应服务商的模型 ID | `deepseek-chat` |
| API Key | 服务商后台获取 | `sk-xxxxxxxx` |
| Base URL | OpenAI 兼容的 API 地址 | `https://api.deepseek.com/v1` |
| 代理 URL（可选） | 浏览器直连被 CORS 拦截时填写，或填自建后端地址 | `http://127.0.0.1:8000/v1/chat/completions` |
| OCR Endpoint（可选） | PaddleOCR-VL 截图识别表格（远期能力，预留） | `http://127.0.0.1:8090/ocr` |

**默认服务商地址：**

| 服务商 | 默认模型 | 默认 Base URL |
|---|---|---|
| DeepSeek | `deepseek-chat` | `https://api.deepseek.com/v1` |
| 通义千问 | `qwen-plus` | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| 智谱 GLM | `glm-4-flash` | `https://open.bigmodel.cn/api/paas/v4` |
| Kimi | `moonshot-v1-8k` | `https://api.moonshot.cn/v1` |
| OpenAI | `gpt-4o-mini` | `https://api.openai.com/v1` |

> ⚠️ 未配置 API Key 时自动进入**演示模式**，全流程可体验（返回内置示例），仅 AI 答疑不调用真实模型。

**技术依赖（均通过 CDN 引入，无需安装）：**
- [SheetJS](https://cdn.jsdelivr.net/npm/xlsx@0.18.5) `xlsx@0.18.5` — Excel/CSV 解析
- [ECharts](https://cdn.jsdelivr.net/npm/echarts@5.4.3) `echarts@5.4.3` — 图表渲染（懒加载）

---

## 6. 贡献指引

本项目结构极简，欢迎贡献：

```
salesradar-app.html   # 全部前端逻辑（HTML + CSS + 原生 JS 单文件）
README.md             # 本文档
```

**开发流程：**
1. Fork / 复制本仓库
2. 直接编辑 `salesradar-app.html`（单文件，无需构建；改完浏览器刷新即可见效果）
3. 本地验证：用真实销售 Excel 上传，测试解析、问数、图表、导出全链路
4. 提交 Pull Request，并在描述中说明：改动点、测试数据、预期效果

**代码约定：**
- 保持**单文件、零构建**原则，勿引入打包工具或前端框架
- 新增第三方库请走 CDN，并在 README「技术依赖」中登记
- 设计遵循极简蓝调 Design Token（见文件顶部 `:root` 变量），不随意新增颜色/圆角
- JS 保持原生 ES，避免过度封装；关键函数加简短注释
- 涉及数据注入 / AI 上下文的改动，必须补充端到端验证（真实数据跑通再提交）

**Issue 反馈：** 请附上复现步骤、数据样例（脱敏）、浏览器与控制台报错。

---

## 7. 许可证信息

本项目以 **MIT License** 发布。

```
MIT License

Copyright (c) 2026 SalesRadar 作者

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

> 如需更换为 Apache-2.0、GPL 等许可证，或添加版权持有人信息，请修改本文件顶部声明。

---

*SalesRadar · 让销售数据自己开口说话。*
