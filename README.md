# Jordan Research Map

A platform that collects Arabic and English research from Jordanian institutions using OpenAlex, classifies it, and shows it in a dashboard for the Higher Council for Science and Technology.

## Installation

```
python -m pip install -r requirements.txt
```

## Run

```
python -m uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/health`. You should see `{"status":"ok"}`.

## Test

```
python -m pytest
```

## Note

`key.txt` holds the OpenAlex API key. It is secret and must never be pushed to GitHub.