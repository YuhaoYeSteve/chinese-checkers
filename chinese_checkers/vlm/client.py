import requests
import json
from config import VLM_API_URL, VLM_API_KEY, VLM_MODEL, VLM_MAX_TOKENS, VLM_TEMPERATURE


class VLMClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or VLM_API_KEY
        self.api_url = VLM_API_URL
        self.model = VLM_MODEL

    def analyze_board(self, board_image, prompt):
        if not self.api_key:
            return {"error": "API key not configured"}

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": board_image}}
                    ]
                }
            ],
            "max_tokens": VLM_MAX_TOKENS,
            "temperature": VLM_TEMPERATURE
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            return {"error": str(e)}

    def get_move_suggestion(self, board_state):
        prompt = "分析当前六角跳棋局面，给出最佳移动建议。"
        return self.analyze_board(board_state, prompt)
