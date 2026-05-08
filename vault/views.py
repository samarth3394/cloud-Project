import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib import messages
from django.http import HttpResponseRedirect, JsonResponse
from django.utils import timezone
from django.db.models import Sum, Q
from django.conf import settings
from .models import FileVault, Folder, FileVersion, SharedFile
from .firebase_utils import upload_file_to_firebase, delete_file_from_firebase, get_signed_url


def index(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'vault/index.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(request, "Account created successfully!")
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


def _get_storage_stats(user):
    """Get user's storage usage statistics."""
    total_used = FileVault.objects.filter(user=user, is_trashed=False).aggregate(
        total=Sum('size'))['total'] or 0
    max_storage = settings.MAX_STORAGE_PER_USER
    percent = round((total_used / max_storage) * 100, 1) if max_storage > 0 else 0
    return {
        'total_used': total_used,
        'max_storage': max_storage,
        'percent': min(percent, 100),
        'total_files': FileVault.objects.filter(user=user, is_trashed=False).count(),
        'total_images': FileVault.objects.filter(
            user=user, is_trashed=False,
            filename__iregex=r'\.(png|jpg|jpeg|gif|webp|svg|bmp)$').count(),
    }


def _sidebar_context(request):
    """Build common sidebar context."""
    user = request.user
    return {
        'storage_stats': _get_storage_stats(user),
        'starred_count': FileVault.objects.filter(user=user, is_starred=True, is_trashed=False).count(),
        'trash_count': FileVault.objects.filter(user=user, is_trashed=True).count(),
        'shared_count': SharedFile.objects.filter(shared_with=user).count(),
    }


@login_required
def dashboard(request, folder_id=None):
    query = request.GET.get('q')
    current_folder = None
    if folder_id:
        current_folder = get_object_or_404(Folder, id=folder_id, user=request.user)

    if query:
        files = FileVault.objects.filter(user=request.user, is_trashed=False, filename__icontains=query)
        folders = Folder.objects.filter(user=request.user, name__icontains=query)
    else:
        files = FileVault.objects.filter(user=request.user, folder=current_folder, is_trashed=False)
        folders = Folder.objects.filter(user=request.user, parent=current_folder)

    # Recent files for Quick Access
    recent_files = FileVault.objects.filter(
        user=request.user, is_trashed=False, last_accessed__isnull=False
    ).order_by('-last_accessed')[:4]

    # Breadcrumbs
    breadcrumbs = []
    temp = current_folder
    while temp:
        breadcrumbs.insert(0, temp)
        temp = temp.parent

    context = {
        'files': files, 'folders': folders,
        'current_folder': current_folder, 'breadcrumbs': breadcrumbs,
        'query': query, 'recent_files': recent_files,
        'view': request.GET.get('view', 'grid'),
        'active_page': 'drive',
    }
    context.update(_sidebar_context(request))
    return render(request, 'vault/dashboard.html', context)


@login_required
def recent_files(request):
    files = FileVault.objects.filter(
        user=request.user, is_trashed=False
    ).order_by('-last_accessed', '-uploaded_at')[:50]
    context = {'files': files, 'active_page': 'recent'}
    context.update(_sidebar_context(request))
    return render(request, 'vault/recent.html', context)


@login_required
def starred_files(request):
    files = FileVault.objects.filter(user=request.user, is_starred=True, is_trashed=False)
    context = {'files': files, 'active_page': 'starred'}
    context.update(_sidebar_context(request))
    return render(request, 'vault/starred.html', context)


@login_required
def trash_view(request):
    files = FileVault.objects.filter(user=request.user, is_trashed=True)
    context = {'files': files, 'active_page': 'trash'}
    context.update(_sidebar_context(request))
    return render(request, 'vault/trash.html', context)


@login_required
def shared_with_me(request):
    shared = SharedFile.objects.filter(shared_with=request.user).select_related('file', 'shared_by')
    context = {'shared_files': shared, 'active_page': 'shared'}
    context.update(_sidebar_context(request))
    return render(request, 'vault/shared.html', context)


@login_required
def storage_analytics(request):
    stats = _get_storage_stats(request.user)
    # File type breakdown
    all_files = FileVault.objects.filter(user=request.user, is_trashed=False)
    type_breakdown = {
        'images': {'count': 0, 'size': 0},
        'documents': {'count': 0, 'size': 0},
        'pdfs': {'count': 0, 'size': 0},
        'videos': {'count': 0, 'size': 0},
        'others': {'count': 0, 'size': 0},
    }
    for f in all_files:
        if f.is_image:
            type_breakdown['images']['count'] += 1
            type_breakdown['images']['size'] += f.size
        elif f.is_pdf:
            type_breakdown['pdfs']['count'] += 1
            type_breakdown['pdfs']['size'] += f.size
        elif f.is_document or f.is_spreadsheet:
            type_breakdown['documents']['count'] += 1
            type_breakdown['documents']['size'] += f.size
        elif f.is_video:
            type_breakdown['videos']['count'] += 1
            type_breakdown['videos']['size'] += f.size
        else:
            type_breakdown['others']['count'] += 1
            type_breakdown['others']['size'] += f.size

    context = {
        'storage_stats': stats,
        'type_breakdown': type_breakdown,
        'active_page': 'analytics',
    }
    context.update(_sidebar_context(request))
    return render(request, 'vault/analytics.html', context)


@login_required
def create_folder(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        parent_id = request.POST.get('parent_id')
        parent = None
        if parent_id:
            parent = get_object_or_404(Folder, id=parent_id, user=request.user)
        if name:
            Folder.objects.get_or_create(name=name, user=request.user, parent=parent)
            messages.success(request, f"Folder '{name}' created!")
        if parent:
            return redirect('dashboard_with_folder', folder_id=parent.id)
    return redirect('dashboard')


@login_required
def upload_file(request):
    if request.method == 'POST' and request.FILES.get('file'):
        file_obj = request.FILES['file']
        folder_id = request.POST.get('folder_id')
        folder = None
        if folder_id:
            folder = get_object_or_404(Folder, id=folder_id, user=request.user)

        if file_obj.size > settings.MAX_FILE_SIZE:
            messages.error(request, "File size exceeds 1GB limit.")
            return redirect('dashboard')

        # Check storage limit
        current_usage = FileVault.objects.filter(
            user=request.user, is_trashed=False).aggregate(total=Sum('size'))['total'] or 0
        if current_usage + file_obj.size > settings.MAX_STORAGE_PER_USER:
            messages.error(request, "Storage limit exceeded! Upgrade or delete some files.")
            return redirect('dashboard')

        # Check if a file with the same name exists (versioning)
        existing = FileVault.objects.filter(
            user=request.user, folder=folder, filename=file_obj.name, is_trashed=False
        ).first()

        try:
            blob_path, public_url = upload_file_to_firebase(file_obj, request.user.id)

            if existing:
                # Save current version to history
                FileVersion.objects.create(
                    file=existing,
                    version_number=existing.version,
                    file_url=existing.file_url,
                    file_path_in_storage=existing.file_path_in_storage,
                    size=existing.size,
                    created_by=request.user,
                )
                # Update existing file
                existing.file_url = public_url
                existing.file_path_in_storage = blob_path
                existing.size = file_obj.size
                existing.file_type = file_obj.content_type
                existing.version += 1
                existing.last_accessed = timezone.now()
                existing.save()
                messages.success(request, f"'{file_obj.name}' updated to v{existing.version}!")
            else:
                FileVault.objects.create(
                    user=request.user, folder=folder,
                    filename=file_obj.name, file_url=public_url,
                    file_path_in_storage=blob_path, size=file_obj.size,
                    file_type=file_obj.content_type, share_token=str(uuid.uuid4()),
                    last_accessed=timezone.now(),
                )
                messages.success(request, f"'{file_obj.name}' uploaded!")
        except Exception as e:
            messages.error(request, f"Upload failed: {str(e)}")

        if folder:
            return redirect('dashboard_with_folder', folder_id=folder.id)
    return redirect('dashboard')


@login_required
def delete_file(request, file_id):
    """Move file to trash (soft delete)."""
    file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
    file_record.is_trashed = True
    file_record.trashed_at = timezone.now()
    file_record.save()
    messages.success(request, f"'{file_record.filename}' moved to Trash.")
    return redirect('dashboard')


@login_required
def restore_file(request, file_id):
    """Restore file from trash."""
    file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
    file_record.is_trashed = False
    file_record.trashed_at = None
    file_record.save()
    messages.success(request, f"'{file_record.filename}' restored!")
    return redirect('trash')


@login_required
def permanent_delete(request, file_id):
    """Permanently delete a file from trash and Firebase."""
    file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
    try:
        delete_file_from_firebase(file_record.file_path_in_storage)
        # Also delete all versions
        for ver in file_record.versions.all():
            try:
                delete_file_from_firebase(ver.file_path_in_storage)
            except:
                pass
        file_record.delete()
        messages.success(request, "File permanently deleted.")
    except Exception as e:
        messages.error(request, f"Deletion failed: {str(e)}")
    return redirect('trash')


@login_required
def empty_trash(request):
    """Permanently delete all trashed files."""
    trashed = FileVault.objects.filter(user=request.user, is_trashed=True)
    for f in trashed:
        try:
            delete_file_from_firebase(f.file_path_in_storage)
        except:
            pass
    trashed.delete()
    messages.success(request, "Trash emptied!")
    return redirect('trash')


@login_required
def toggle_star(request, file_id):
    file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
    file_record.is_starred = not file_record.is_starred
    file_record.save()
    return JsonResponse({'starred': file_record.is_starred})


@login_required
def download_file(request, file_id):
    file_record = get_object_or_404(FileVault, id=file_id)
    
    # Check access: owner or shared
    is_owner = file_record.user == request.user
    is_shared = SharedFile.objects.filter(file=file_record, shared_with=request.user).exists()
    
    if not is_owner and not is_shared:
        from django.http import Http404
        raise Http404("You do not have permission to download this file.")
        
    file_record.last_accessed = timezone.now()
    file_record.save()
    signed_url = get_signed_url(file_record.file_path_in_storage)
    return HttpResponseRedirect(signed_url)


@login_required
def preview_file(request, file_id):
    """File preview page for images, PDFs, etc."""
    file_record = get_object_or_404(FileVault, id=file_id)
    # Check access: owner or shared
    is_owner = file_record.user == request.user
    is_shared = SharedFile.objects.filter(file=file_record, shared_with=request.user).exists()
    if not is_owner and not is_shared:
        messages.error(request, "You don't have access to this file.")
        return redirect('dashboard')

    file_record.last_accessed = timezone.now()
    file_record.save()
    signed_url = get_signed_url(file_record.file_path_in_storage)
    versions = file_record.versions.all()

    context = {
        'file': file_record, 'preview_url': signed_url,
        'versions': versions, 'is_owner': is_owner,
    }
    context.update(_sidebar_context(request))
    return render(request, 'vault/preview.html', context)


@login_required
def file_versions(request, file_id):
    """View all versions of a file."""
    file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
    versions = file_record.versions.all()
    context = {'file': file_record, 'versions': versions}
    context.update(_sidebar_context(request))
    return render(request, 'vault/versions.html', context)


@login_required
def share_file_with_user(request, file_id):
    """Share a file with another user."""
    if request.method == 'POST':
        file_record = get_object_or_404(FileVault, id=file_id, user=request.user)
        username = request.POST.get('username')
        permission = request.POST.get('permission', 'view')
        try:
            target_user = User.objects.get(username=username)
            if target_user == request.user:
                messages.error(request, "You can't share with yourself!")
            else:
                SharedFile.objects.update_or_create(
                    file=file_record, shared_with=target_user,
                    defaults={'shared_by': request.user, 'permission': permission}
                )
                messages.success(request, f"Shared '{file_record.filename}' with {username}!")
        except User.DoesNotExist:
            messages.error(request, f"User '{username}' not found.")
    return redirect('preview_file', file_id=file_id)


@login_required
def delete_folder(request, folder_id):
    """Move all files in folder to trash, then delete the folder."""
    folder = get_object_or_404(Folder, id=folder_id, user=request.user)
    parent = folder.parent

    def trash_folder_contents(fld):
        """Recursively move all files to trash."""
        for file in fld.files.filter(is_trashed=False):
            file.is_trashed = True
            file.trashed_at = timezone.now()
            file.folder = None  # Remove folder reference before deleting folder
            file.save()
        for sub in fld.subfolders.all():
            trash_folder_contents(sub)

    try:
        trash_folder_contents(folder)
        folder_name = folder.name
        folder.delete()
        messages.success(request, f"Folder '{folder_name}' deleted. Files moved to Trash.")
    except Exception as e:
        messages.error(request, f"Deletion failed: {str(e)}")

    if parent:
        return redirect('dashboard_with_folder', folder_id=parent.id)
    return redirect('dashboard')


def share_file(request, token):
    file_record = get_object_or_404(FileVault, share_token=token, is_trashed=False)
    signed_url = get_signed_url(file_record.file_path_in_storage)
    return render(request, 'vault/share.html', {'file': file_record, 'download_url': signed_url})
