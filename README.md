# Instagram Login — Supabase + Render Deployment Guide

## Step 1 — Create your Supabase database

1. Go to https://supabase.com and sign up / log in
2. Click **New project**, give it a name (e.g. `instagram-login`), set a password, pick a region
3. Wait ~1 minute for it to spin up
4. In the left sidebar go to **SQL Editor** → **New query**
5. Paste the contents of `setup.sql` and click **Run**
   - This creates the `login_attempts` table
6. Go to **Settings → API**
7. Copy two things:
   - **Project URL** (looks like `https://xxxx.supabase.co`)
   - **service_role** secret key (under "Project API keys" — use service_role, NOT anon)

---

## Step 2 — Deploy to Render

1. Push this project folder to a **GitHub repo**
   ```bash
   git init
   git add .
   git commit -m "instagram login app"
   gh repo create instagram-login --public --push   # or use GitHub Desktop
   ```

2. Go to https://render.com and sign up / log in

3. Click **New → Web Service**

4. Connect your GitHub repo

5. Render will auto-detect Python. Set these:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn server:app`
   - **Instance type:** Free

6. Under **Environment Variables** add:
   ```
   SUPABASE_URL   = https://your-project-id.supabase.co
   SUPABASE_KEY   = your-service-role-key
   ```

7. Click **Deploy** — Render gives you a live URL like `https://instagram-login-xxxx.onrender.com`

---

## Step 3 — Test it

- **Login page** → `https://your-app.onrender.com`
- **Admin panel** → `https://your-app.onrender.com/admin`

Enter any credentials on the login page, then check the admin panel — you'll see the entry appear live from Supabase.

---

## Run locally (optional)

```bash
# 1. Copy env file and fill in your keys
cp .env.example .env

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start server
python3 server.py
```

Then open http://localhost:5000

---

## Project structure

```
instagram-deploy/
├── server.py          ← Flask app (API + admin)
├── requirements.txt   ← Python dependencies
├── Procfile           ← Tells Render how to start the app
├── setup.sql          ← Supabase table creation SQL
├── .env.example       ← Template for your env vars
├── static/
│   └── index.html     ← Instagram login UI
└── README.md
```
