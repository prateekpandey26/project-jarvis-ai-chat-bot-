
import requests
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent?key=AIzaSyCFy2P9QuiNGUfR8SqUufMWT9AxMNiv0Qg"
headers = {"Content-Type": "application/json"}
data = {
    "contents": [
        {"parts": [
            {"text": "what is coding"}
        ]}
    ]
}
response = requests.post(url, headers=headers, json=data)
if response.status_code == 200:
    result = response.json()
    print(result["candidates"][0]["content"]["parts"][0]["text"])
else:
    print("Sorry, I couldn't get a response from Gemini.")

