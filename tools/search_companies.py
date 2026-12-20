from collections.abc import Generator
from typing import Any
import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage


class SearchCompaniesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query", "")).strip()
        if not query:
            yield self.create_text_message("Parameter 'query' is required.")
            return

        try:
            limit = max(1, min(20, int(tool_parameters.get("limit", 5))))
        except (TypeError, ValueError):
            limit = 5

        api_key = str((self.runtime.credentials or {}).get("api_key") or "").strip()

        headers = {
            "User-Agent": "Dify-Plugin/86HC-HongKong-Company (Python)",
            "Accept": "application/json",
        }
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
            headers["X-API-Key"] = api_key

        try:
            resp = requests.get(
                "https://www.86hc.com/wp-json/hkquery/v1/mcp/search",
                params={"query": query, "limit": limit},
                headers=headers,
                timeout=20,
            )
            resp.raise_for_status()
            data = resp.json()
            yield self.create_json_message(data)
        except Exception as e:
            yield self.create_text_message(f"Error executing 86HC company search: {str(e)}")
