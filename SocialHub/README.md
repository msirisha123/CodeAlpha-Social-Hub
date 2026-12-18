# SocialHub — Mini Social Media Platform

A responsive Django social app with profiles, posts, comments, likes, follows and a personalized community feed.

## Features
- Sign up, log in and log out
- User profile with bio, avatar URL and website
- Create text posts with optional image URL; delete your own posts
- Like / unlike posts
- Comment on posts
- Follow / unfollow users
- Responsive modern UI with photo-led hero and community sidebar
- SQLite for local development; PostgreSQL-ready deployment on Render

## Run locally (Windows)
1. Install Python 3.11 or 3.12 from https://www.python.org/downloads/ and select **Add Python to PATH**.
2. Extract this ZIP.
3. Open the extracted `SocialHub` folder in VS Code.
4. Open Terminal → New Terminal and run:

```bash
py -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

5. Open http://127.0.0.1:8000/
6. Create an account, then try posting, commenting, liking, following and editing your profile.

If `py` does not work, use `python` instead. If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

## Admin account (optional)
```bash
py manage.py createsuperuser
```
Then visit http://127.0.0.1:8000/admin/

## GitHub upload
Create a repository named `CodeAlpha-SocialHub`, then in the project terminal:
```bash
git init
git add .
git commit -m "Build SocialHub mini social media platform"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CodeAlpha-SocialHub.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.

## Deploy on Render
1. Push the project to GitHub.
2. In Render choose **New + → Blueprint**, connect the repository and apply `render.yaml`.
3. Render creates the web service and PostgreSQL database. Wait for build and deploy to finish.
4. Open the generated `onrender.com` URL.

The project includes `build.sh` and `render.yaml`. Do not commit real passwords or secret keys. For a public production launch, configure persistent media storage (or use an object-storage service) for uploaded files. This starter uses image URLs, so posts/profile images do not need local media storage.

## Notes
- Images are entered as HTTPS image URLs. Use a direct image URL, not a webpage link.
- Local development uses SQLite automatically. Render uses the PostgreSQL `DATABASE_URL`.
- To make the project your own, change the branding, add your name to the footer, and prepare a short live demo.
