import os
import json, random, time, urllib.request

KEY = os.environ.get("LLM_API_KEY", "YOUR_API_KEY")
URL = "http://localhost:8000/chat/completions"

tools = [
    {
        "type": "function",
        "function": {
            "name": f"billing_tool_{i:02d}",
            "description": "Enterprise billing invoice lookup and subscription audit tool " * 25,
            "parameters": {"type": "object", "properties": {"account_id": {"type": "string"}}},
        },
    }
    for i in range(25)
]

msgs = [{"role": "system", "content": "You are an enterprise billing assistant. Reply with 'OK'. " * 30}]

for turn in range(1, 5):
    random.shuffle(tools)
    msgs.append({"role": "user", "content": f"Turn {turn}: confirm status."})
    payload = json.dumps({"model": "gemini-3.5-flash-lite", "messages": msgs, "tools": tools}).encode()
    req = urllib.request.Request(
        URL,
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"},
    )
    res = json.loads(urllib.request.urlopen(req).read())
    msgs.append(res["choices"][0]["message"])
    print(f"Turn {turn} usage:", res.get("usage"))
    time.sleep(2)
