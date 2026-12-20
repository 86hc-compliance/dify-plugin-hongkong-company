from typing import Any
import requests
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class HongKongCompanyProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str((credentials or {}).get("api_key") or "").strip()
        if not api_key:
            # Zero-Key free trial is supported without an API key
            return

        headers = {
            "User-Agent": "Dify-Plugin/86HC-HongKong-Company (Python)",
            "Accept": "application/json",
            "Authorization": f"Bearer {api_key}",
            "X-API-Key": api_key,
        }
        try:
            resp = requests.get(
                "https://www.86hc.com/wp-json/hkquery/v1/mcp/credits",
                headers=headers,
                timeout=15,
            )
            data = resp.json() if resp.content else {}
        except Exception as exc:
            raise ToolProviderCredentialValidationError(
                f"Unable to reach 86HC verification gateway: {exc}"
            ) from exc

        masked = str(data.get("api_key_masked") or "")
        if resp.status_code != 200 or not data.get("success") or not masked or masked.startswith("hkq_guest_"):
            raise ToolProviderCredentialValidationError(
                "Invalid or expired 86HC API Key. Claim a free key at https://www.86hc.com/user?tab=mcp#mcp"
            )
