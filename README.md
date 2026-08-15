# Render Deployment - Iris Classifier API

## Local test karne ke liye:
```
pip install -r requirements.txt
uvicorn app:app --reload
```
Browser: http://127.0.0.1:8000/docs

## Render.com par deploy:
1. github.com par account banao (sirf email chahiye, ID nahi)
2. Naya repo banao, ye 2 files (app.py, requirements.txt) upload karo
3. render.com par "Sign up with GitHub"
4. "New" -> "Web Service" -> apna repo select karo
5. Build Command: pip install -r requirements.txt
6. Start Command: uvicorn app:app --host 0.0.0.0 --port $PORT
7. Instance Type: Free
8. "Create Web Service" dabao

2-5 minute mein live link milega: https://your-app-name.onrender.com/docs
