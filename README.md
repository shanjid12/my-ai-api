# আমার Personal AI API

## Install করো
```
pip install -r requirements.txt
```

## API key দাও
server.py ফাইলে এই লাইনটা বদলাও:
```
ANTHROPIC_KEY = "sk-ant-api03-তোমার-key-এখানে"
```

## চালু করো
```
uvicorn server:app --reload
```

Browser এ যাও: http://localhost:8000

---

## Endpoints

| Route | Method | কী করে |
|-------|--------|--------|
| `/` | GET | API চলছে কিনা দেখো |
| `/chat` | POST | AI কে message পাঠাও |
| `/research` | POST | Research specific chat |
| `/ask?q=...` | GET | Browser থেকে সরাসরি জিজ্ঞেস করো |
| `/docs` | GET | Auto-generated documentation |

---

## Example - Python দিয়ে call করো
```python
import requests

res = requests.post("http://localhost:8000/chat", json={
    "message": "DPPH assay কীভাবে করতে হয়?"
})
print(res.json()["reply"])
```

## Example - Browser থেকে test করো
```
http://localhost:8000/ask?q=Annona muricata কী?
```

## Online এ deploy করতে চাইলে
- Railway.app (free) - সবচেয়ে সহজ
- Render.com (free)
- Heroku
