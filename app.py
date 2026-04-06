import os
import json
import requests
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()
# OpenAIのAPIキー
api_key = os.environ.get("API_KEY")
# OpenAI APIのエンドポイント
url = "https://api.openai.com/v1/chat/completions"

messages = [{"role": "system", "content": "あなたは親身な心理カウンセラーです。ユーザーの悩みに優しく寄り添って回答してください。"}]

while True:
    user_input = input("あなた: ")
    if user_input == "終了":
        print("対話を終了します。ありがとうございました。")
        break
    messages.append({"role": "user", "content": user_input})

    # OpenAI APIへのリクエスト
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    data = {
        "model": "gpt-3.5-turbo",
        "messages": messages
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    # 応答を表示
    assistant_response = result["choices"][0]["message"]["content"]
    print(f"カウンセラー: {assistant_response}")

    # 応答をメッセージ履歴に追加
    messages.append({"role": "assistant", "content": assistant_response})