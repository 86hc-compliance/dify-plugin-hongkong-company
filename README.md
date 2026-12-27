**English** | [繁體中文](#繁體中文說明與安裝指南) | [简体中文](#简体中文说明与安装指南)

# Hong Kong Company Search & KYB Plugin for Dify

Official Dify Plugin for Hong Kong corporate search, statutory KYB verification, ICRIS filing index inspection, and corporate bank account opening pre-screening.

- **Author / Operator**: HC BUSINESS LIMITED (恒誠商務有限公司 · Brand: 86HC)
- **Statutory Regulatory Licence**: Licensed Trust or Company Service Provider under the Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615), Licence No. `TC006431`
- **Platform**: https://www.86hc.com/en/due-diligence
- **Dify Marketplace**: https://marketplace.dify.ai/plugin/86hc-compliance/hongkong_company
- **Source Repository**: https://github.com/86hc-compliance/dify-plugin-hongkong-company
- **Support Contact**: support@86hc.com

## Included Tools

1. **`search_companies`**: Search 3.94M+ live and dissolved Hong Kong corporations by English name, Chinese name, 8-digit Business Registration Number (BRN / UBI), or 7-digit Companies Registry Number (CR No., `<= 3352767` or `F`+7 digits for registered non-Hong Kong companies).
   - Parameters: `query` (required, string), `limit` (optional, number, `1-20`, default `5`).
2. **`get_company_details`**: Retrieve a full statutory profile including legal names, verified 8-digit BRN / UBI, legacy CR No. (if incorporated on or before 26 December 2023), registered office address, former names history, and verified ICRIS filing summary.
   - Parameters: `company` (required, string).
3. **`get_company_filings`**: Inspect official Companies Registry (ICRIS) filing records containing authentic barcodes, filing dates, form codes (`NAR1`, `NNC1`, `ND2A`, Articles of Association), page counts, and HKD tariffs.
   - Parameters: `identifier` (required, string), `form_code` (optional, string).
4. **`assess_bank_eligibility`**: Free pre-screening for corporate bank account opening eligibility, KYC document readiness checklist, and official tariffs for HSBC Hong Kong and OCBC Bank (Hong Kong).
   - Parameters: `company` (required, string), `target_bank` (optional, select: `all`, `hsbc`, `ocbc`).

## Setup & Configuration

### Install from Dify Marketplace
1. Open the official listing at [Hong Kong Company Search & KYB (86HC)](https://marketplace.dify.ai/plugin/86hc-compliance/hongkong_company), or open your Dify workspace and navigate to **Plugins -> Marketplace**.
2. Search for **Hong Kong Company Search & KYB (86HC)** and click **Install**.

### Install from `.difypkg`
1. Download the release package `hongkong_company-1.0.1.difypkg` (or package from source with `dify plugin package`).
2. In Dify, navigate to **Plugins -> Install plugin -> Local Package File** and upload the `.difypkg` file.

### Configuration
1. Open **Plugins -> Hong Kong Company Search & KYB (86HC) -> Authorize**.
2. Leave **86HC API Key** blank to use the Zero-Key free tier immediately, or paste your `hkq_live_...` key for higher daily quotas.

## Required APIs and Credentials

- **API Key**: **Optional**. Zero-Key free trial works out of the box (daily free IP quota applies).
- **Higher Quotas**: Claim a free `hkq_live_...` API key at https://www.86hc.com/user?tab=mcp#mcp to unlock higher daily search and company profile lookup quotas.
- Credentials entered in Dify are stored encrypted inside your Dify workspace and transmitted over HTTPS as `Authorization: Bearer <key>` and `X-API-Key: <key>` headers solely when validating credentials or invoking the 86HC read-only API.

## Connection Requirements

- Outbound **HTTPS (TLS 1.2+)** access to `https://www.86hc.com` on port `443`.
- Fixed read-only endpoints invoked by this plugin:
  - `GET https://www.86hc.com/wp-json/hkquery/v1/mcp/credits` (credential validation only, when an API key is provided)
  - `GET https://www.86hc.com/wp-json/hkquery/v1/mcp/search`
  - `POST https://www.86hc.com/wp-json/hkquery/v1/mcp/batch-company-detail`
  - `GET https://www.86hc.com/wp-json/hkquery/v1/mcp/company-filings`
  - `POST https://www.86hc.com/wp-json/hkquery/v1/mcp/bank-eligibility`
- Request timeouts: `15` seconds for credential validation and `20` seconds for tool calls.
- No inbound ports, webhooks, shell access, code execution, database connections, or arbitrary URL fetching are required.

## Usage Examples

- **Dify Agent / Chatflow prompt**: "Look up HC BUSINESS LIMITED, verify its 8-digit BRN and statutory status, and list its latest Form NAR1 filing dates."
- **Dify Workflow (Supplier KYB)**: Pass a vendor's company name or 8-digit BRN from an input node into **`search_companies`**, then feed the returned identifier into **`get_company_details`** and **`get_company_filings`** (`form_code: NAR1`).
- **Bank Readiness Check**: Pass a Hong Kong company identifier into **`assess_bank_eligibility`** with `target_bank: hsbc` or `ocbc` to review required KYC documentation and official tariff tiers.

## Privacy Policy & Terms

- In-package policy: [`PRIVACY.md`](./PRIVACY.md)
- Hosted Privacy Policy: https://www.86hc.com/en/privacy-policy
- Terms of Service: https://www.86hc.com/en/terms-of-service

## Development & Packaging

Source repository: https://github.com/86hc-compliance/dify-plugin-hongkong-company

```bash
dify plugin package . -o hongkong_company-1.0.1.difypkg
```

License: MIT (`LICENSE`).

---

## 繁體中文說明與安裝指南

本插件為 **86HC（86hc.com）** 官方維護的 Dify 原生工具插件（MIT 協議，開源可審計），支援免 Key 試用，可直接編排至 Dify Agent、Chatflow 及工作流節點。

### 包含的 4 項工具
1. **`search_companies`**：按中文名稱、英文名稱、8 位商業登記號碼（BRN／UBI）或 7 位公司編號（`<= 3352767` 或註冊非香港公司 `F`+7 位）檢索 394 萬+ 香港公司。
2. **`get_company_details`**：獲取法定中英文全稱、8 位 BRN／UBI、舊 7 位公司編號（如於 2023-12-26 或之前成立）、註冊辦事處地址、曾用名歷史及已核驗官方存檔摘要。
3. **`get_company_filings`**：查詢香港公司註冊處（ICRIS）具備真實條形碼的法定存檔文件索引（`NAR1`、`NNC1`、`ND2A`、組織章程細則）、日期、頁數及港幣收費標準。
4. **`assess_bank_eligibility`**：免費預評估香港滙豐銀行（HSBC）及華僑銀行（香港）（OCBC）商業銀行開戶條件、KYC 文件清單與官方收費標準（銀行保留獨立終審權）。

### 安裝與授權方式
- **方式一（推薦）**：於 Dify 工作台開啟 **插件 -> Marketplace**，搜尋 **Hong Kong Company Search & KYB (86HC)** 點擊安裝（或前往上方 Dify Marketplace 官方頁面）。
- **方式二（離線包）**：下載 `hongkong_company-1.0.1.difypkg`，進入 **插件 -> 安裝插件 -> 本地包檔案** 上載安裝。
- **授權說明**：開啟插件授權頁後，**留空 API Key 即可直接免 Key 試用**（適用每日免費 IP 額度）；如需提升每日查詢限額，可填入免費申請的 `hkq_live_...` 密鑰。

### 常用工作流範例
- **供應商盡調對話**：輸入「查詢 HC BUSINESS LIMITED 的 8 位 BRN、法定狀況與最新周年申報表（NAR1）存檔日期」。
- **銀行開戶資料核對**：將公司名稱或 BRN 傳入 `assess_bank_eligibility`，參數 `target_bank` 設為 `hsbc` 或 `ocbc`，自動輸出需備齊的 KYC 證明文件清單。

---

## 简体中文说明与安装指南

本插件为 **86HC（86hc.com）** 官方维护的 Dify 原生工具插件（MIT 协议，开源可审计），支持免 Key 试用，可直接编排进 Dify Agent、Chatflow 与工作流节点中。

### 包含的 4 项工具
1. **`search_companies`**：按中文名称、英文名称、8 位商业登记号码（BRN / UBI）或 7 位公司编号（`<= 3352767` 或注册非香港公司 `F`+7 位）检索 394 万+ 香港公司。
2. **`get_company_details`**：获取法定中英文全称、8 位 BRN / UBI、旧 7 位公司编号（如于 2023-12-26 或之前成立）、注册办事处地址、曾用名历史及已核验官方存档摘要。
3. **`get_company_filings`**：查询香港公司注册处（ICRIS）具备真实条形码的法定存档文件索引（`NAR1`、`NNC1`、`ND2A`、组织章程细则）、日期、页数及港币收费标准。
4. **`assess_bank_eligibility`**：免费预评估香港汇丰银行（HSBC）及华侨银行（香港）（OCBC）商业银行开户条件、KYC 材料清单与官方收费标准（银行保留独立终审审批权）。

### 安装与授权方式
- **方式一（推荐）**：在 Dify 工作台打开 **插件 -> Marketplace**，搜索 **Hong Kong Company Search & KYB (86HC)** 点击安装（或访问上方 Dify Marketplace 官方页面）。
- **方式二（离线包）**：下载 `hongkong_company-1.0.1.difypkg`，进入 **插件 -> 安装插件 -> 本地包文件** 上传安装。
- **授权说明**：打开插件授权页后，**留空 API Key 即可直接免 Key 试用**（适用每日免费 IP 额度）；如需提升每日查询限额，可填入免费申请的 `hkq_live_...` 密钥。

### 常用工作流示例
- **供应商尽调对话**：输入「查询 HC BUSINESS LIMITED 的 8 位 BRN、法定状况与最新周年申报表（NAR1）存档日期」。
- **银行开户材料核查**：将公司名称或 BRN 传入 `assess_bank_eligibility`，参数 `target_bank` 设为 `hsbc` 或 `ocbc`，自动输出需备齐的 KYC 证明材料清单。
