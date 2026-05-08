# Deployment Guide (Render)

Deployment to Render is easy using the included `render.yaml` file.

## 1. Prepare your Repository
1. Push your code to GitHub or GitLab.
2. Make sure `firebase-credentials.json` is NOT in your repo.

## 2. Deploy on Render
1. Create a [Render](https://render.com/) account.
2. Click **New** > **Blueprints**.
3. Connect your GitHub/GitLab repo.
4. Render will automatically detect the `render.yaml` file and set up:
   - A Web Service (Django + Gunicorn).
   - A PostgreSQL Database.

## 3. Configure Secrets
Once the service is created (or during creation):
1. Go to **Dashboard** > **VSMfiles (Web Service)** > **Secrets**.
2. Click **Create Secret File**.
3. Filename: `firebase-credentials.json`.
4. Paste the contents of your `firebase-credentials.json` here.
5. In **Environment Variables**, ensure `DATABASE_URL` is automatically linked from the Blueprint.

## 4. Final Steps
1. The `buildCommand` in `render.yaml` will handle `collectstatic` and `migrate`.
2. Once the build is successful, your site will be live at `https://VSMfiles.onrender.com`.

## 5. Post-Deployment
- You can create a superuser on Render by going to the **Shell** tab and running:
  `python manage.py createsuperuser`
