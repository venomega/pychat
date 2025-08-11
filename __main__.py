import webview
import os
import requests
import json
import code


MODEL = "qwen/qwen3-235b-a22b:free"
APP_NAME = "pychat"


class Api:
    def __init__(self):
        # TODO: Logic of msg history
        self.messages = []

    def log(self, *msg):
        print(" ".join(str(m) for m in msg))

    def new_msg(self, prompt):
        self.messages.append({
            "role": "user",
            "content": f"{prompt.strip()}"
        })
        return self.messages

    def ask(self, prompt):
        print(f"Received prompt from JavaScript: {prompt}")
        response = requests.post(
                url="https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.get_env_variable('OPENROUTER_API_KEY')}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://github.com/venomega", # Optional. Site URL for rankings on openrouter.ai.
                    "X-Title": APP_NAME, # Optional. Site title for rankings on openrouter.ai.
                    },
                data=json.dumps({
                    "model": MODEL,
                    "messages": self.new_msg(prompt),
                    })
                )
        if response.ok:
            self.messages.append(response.json()['choices'][0]['message'])
            return self.messages[-1]
        else:
            return "Error: " + response.text

    def get_env_variable(self, var_name):
        return os.environ.get(var_name)

def main():
    api = Api()
    webview.create_window(APP_NAME, "index.html", js_api=api)
    webview.start()

if __name__ == "__main__":
    main()

