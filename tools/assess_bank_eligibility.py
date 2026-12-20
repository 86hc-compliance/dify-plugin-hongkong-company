from collections.abc import Generator
from typing import Any
import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage


class AssessBankEligibilityTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        company = str(tool_parameters.get("company", "")).strip()
        if not company:
            yield self.create_text_message("Parameter 'company' is required.")
            return

        target_bank = str(tool_parameters.get("target_bank", "all")).strip() or "all"
        api_key = str((self.runtime.credentials or {}).get("api_key") or "").strip()

        headers = {
            "User-Agent": "Dify-Plugin/86HC-HongKong-Company (Python)",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
            headers["X-API-Key"] = api_key

        try:
            resp = requests.post(
                "https://www.86hc.com/wp-json/hkquery/v1/mcp/bank-eligibility",
                json={"company": company, "target_bank": target_bank},
                headers=headers,
                timeout=20,
            )
            resp.raise_for_status()
            data = resp.json()
            yield self.create_json_message(data)
        except Exception as e:
            yield self.create_text_message(f"Error assessing bank account eligibility: {str(e)}")
