# Privacy Policy — 86HC Hong Kong Company Search & KYB Plugin for Dify

This Dify plugin connects exclusively to the read-only statutory registry intelligence API of **86hc.com** (operated by **HC BUSINESS LIMITED**, Licensed TCSP: `TC006431`).

## Data Collected, Transmitted, and Stored

1. **Search Queries and Company Identifiers**: User-provided company names, 8-digit Business Registration Numbers (BRN / UBI), legacy 7-digit Companies Registry Numbers (CR No.), optional filing form codes, and target bank selections are transmitted over HTTPS (`TLS 1.2+`) to `https://www.86hc.com/wp-json/hkquery/v1/mcp/*` solely to query public statutory corporate registries (Cap. 622), business registration indexes (Cap. 310), and bank eligibility checklists.
2. **API Keys (Optional)**: If you configure an optional `hkq_live_...` API key, it is stored encrypted by your Dify workspace and sent only to `https://www.86hc.com/wp-json/hkquery/v1/mcp/*` in request headers (`Authorization` and `X-API-Key`) for authentication and quota accounting.
3. **No Personal Data Collection by Plugin Code**: This plugin does not read local files, does not execute commands, does not collect end-user personal profiles, and does not transmit data to any third-party service outside `www.86hc.com`.
4. **Retention & Logging**: The plugin itself persists no data or logs locally. Server-side search keywords are processed to fulfill the request and enforce rate limits, and are not sold or shared with third-party advertisers.

## Hosted Policies & Contact

- Full Privacy Policy: https://www.86hc.com/en/privacy-policy
- Terms of Service: https://www.86hc.com/en/terms-of-service
- Contact: support@86hc.com
