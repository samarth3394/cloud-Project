import os
import uuid
from django.conf import settings
from datetime import timedelta

# Track whether Firebase is available
_firebase_available = False

def initialize_firebase():
    global _firebase_available
    try:
        import firebase_admin
        from firebase_admin import credentials

        if firebase_admin._apps:
            _firebase_available = True
            return True

        cred_path = settings.FIREBASE_SERVICE_ACCOUNT_PATH
        if not os.path.isabs(cred_path):
            cred_path = os.path.join(settings.BASE_DIR, cred_path)

        if os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred, {
                'storageBucket': settings.FIREBASE_STORAGE_BUCKET
            })
            _firebase_available = True
            print("[OK] Firebase initialized successfully.")
            return True
        else:
            print(f"[WARN] Firebase credentials not found at {cred_path}. Using local storage fallback.")
            _firebase_available = False
            return False
    except Exception as e:
        print(f"[WARN] Firebase init error: {e}. Using local storage fallback.")
        _firebase_available = False
        return False


def upload_file_to_firebase(file_obj, user_id):
    """Upload file to Firebase Storage, or local media folder as fallback."""
    initialize_firebase()

    if _firebase_available:
        from firebase_admin import storage
        bucket = storage.bucket()
        unique_filename = f"{uuid.uuid4()}_{file_obj.name}"
        blob_path = f"users/{user_id}/{unique_filename}"
        blob = bucket.blob(blob_path)
        blob.upload_from_file(file_obj, content_type=file_obj.content_type)
        return blob_path, blob.public_url
    else:
        # Local storage fallback
        return _save_locally(file_obj, user_id)


def _save_locally(file_obj, user_id):
    """Save file to local media folder when Firebase is unavailable."""
    unique_filename = f"{uuid.uuid4()}_{file_obj.name}"
    rel_path = os.path.join('uploads', str(user_id), unique_filename)
    full_path = os.path.join(settings.MEDIA_ROOT, rel_path)

    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    with open(full_path, 'wb+') as dest:
        for chunk in file_obj.chunks():
            dest.write(chunk)

    # Return path and URL
    media_url = settings.MEDIA_URL if settings.MEDIA_URL.startswith('/') else f"/{settings.MEDIA_URL}"
    public_url = f"{media_url}{rel_path}"
    return rel_path, public_url


def delete_file_from_firebase(blob_path):
    """Delete file from Firebase Storage or local storage."""
    initialize_firebase()

    if _firebase_available:
        from firebase_admin import storage
        bucket = storage.bucket()
        blob = bucket.blob(blob_path)
        if blob.exists():
            blob.delete()
            return True
        return False
    else:
        # Local deletion
        full_path = os.path.join(settings.MEDIA_ROOT, blob_path)
        if os.path.exists(full_path):
            os.remove(full_path)
            return True
        return False


def get_signed_url(blob_path, expiration_minutes=60):
    """Get a signed URL for Firebase file, or local URL as fallback."""
    initialize_firebase()
    
    # Always normalize slashes for URLs, especially on Windows
    blob_path = str(blob_path).replace('\\', '/')

    if _firebase_available:
        from firebase_admin import storage
        bucket = storage.bucket()
        blob = bucket.blob(blob_path)
        url = blob.generate_signed_url(
            expiration=timedelta(minutes=expiration_minutes), method='GET'
        )
        return url
    else:
        # Return local media URL
        media_url = settings.MEDIA_URL if settings.MEDIA_URL.startswith('/') else f"/{settings.MEDIA_URL}"
        return f"{media_url}{blob_path}"
