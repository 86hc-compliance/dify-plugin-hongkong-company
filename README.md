# Hong Kong Company Search & KYB Plugin for Dify

Official Dify Plugin for Hong Kong corporate search, statutory KYB verification, ICRIS filing index inspection, and corporate bank account opening pre-screening.

- **Author / Operator**: HC BUSINESS LIMITED (Brand: 86HC)
- **Statutory Regulatory Licence**: Licensed Trust or Company Service Provider under the Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615), Licence No. `TC006431`
- **Platform**: https://www.86hc.com/en/due-diligence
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
1. Open your Dify workspace and navigate to **Plugins -> Marketplace**.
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
