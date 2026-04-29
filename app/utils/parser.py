import json
import re


def parse_llm_response(result):
    try:
        content = result if isinstance(result, str) else str(result)
        content = re.sub(r"```json\n|\n```", "", content)
        content = content.strip()

        json_match = re.search(r"\{.*\}", content, re.DOTALL)
        if json_match:
            content = json_match.group(0)

        parsed = json.loads(content)
        return parsed.get("short_version", ""), parsed.get("long_version", "")
    except json.JSONDecodeError as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")
    except Exception as e:
        raise Exception(f"Invalid JSON from LLM: {str(e)}")