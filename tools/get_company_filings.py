from collections.abc import Generator
from typing import Any
import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage


class GetCompanyFilingsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        identifier = str(tool_parameters.get("identifier", "")).strip()
        if not identifier:
            yield self.create_text_message("Parameter 'identifier' is required.")
            return

        form_code = str(tool_parameters.get("form_code", "")).strip()
        api_key = str((self.runtime.credentials or {}).get("api_key") or "").strip()

        headers = {
            "User-Agent": "Dify-Plugin/86HC-HongKong-Company (Python)",
            "Accept": "application/json",
        }
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
            headers["X-API-Key"] = api_key

        params = {"identifier": identifier}
        if form_code:
            params["form_code"] = form_code

        try:
            resp = requests.get(
                "https://www.86hc.com/wp-json/hkquery/v1/mcp/company-filings",
                params=params,
                headers=headers,
                timeout=20,
            )
            resp.raise_for_status()
            data = resp.json()
            yield self.create_json_message(data)
        except Exception as e:
            yield self.create_text_message(f"Error inspecting 86HC company filings: {str(e)}")
