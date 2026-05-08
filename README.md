# VSMfiles ☁️

VSMfiles is a production-ready, secure cloud file storage system built with Django and Firebase Storage. It allows users to upload, manage, and share files with ease.

## ✨ Features
- **Secure Authentication**: User signup, login, and session management.
- **File Management**: Upload documents, images, and PDFs to Firebase Cloud Storage.
- **Secure Downloads**: Signed URLs for temporary and private file access.
- **File Sharing**: Generate unique shareable links for public access.
- **Modern UI**: Clean, dark-mode dashboard built with Bootstrap 5 and Glassmorphism.
- **Production Ready**: Configured for PostgreSQL and Render deployment.

## 🚀 Tech Stack
- **Backend**: Python (Django 4.2+)
- **Frontend**: HTML5, CSS3 (Bootstrap 5), JavaScript
- **Storage**: Firebase Storage (Admin SDK)
- **Database**: SQLite (Dev) / PostgreSQL (Prod)
- **Static Files**: WhiteNoise
- **Deployment**: Render

## 🛠️ Local Setup

1. **Clone the repository**
2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Setup Firebase**
   - Follow the [Firebase Setup Guide](DOCS/FIREBASE_SETUP.md) to get your credentials.
5. **Configure environment variables**
   - Copy `.env.example` to `.env` and fill in your details.
6. **Run migrations**
   ```bash
   python manage.py migrate
   ```
7. **Start server**
   ```bash
   python manage.py runserver
   ```

## 📄 Documentation
- [Implementation Plan](implementation_plan.md)
- [Firebase Setup Guide](DOCS/FIREBASE_SETUP.md)
- [Deployment Guide](DOCS/DEPLOYMENT.md)

## 🔐 Security
- File size validation (10MB limit).
- Session-based authentication.
- Secure Firebase integration using Service Account.
