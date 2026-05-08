from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import os
import uuid


class Folder(models.Model):
    name = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='folders')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='subfolders')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        unique_together = ('name', 'user', 'parent')


class FileVault(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='files')
    folder = models.ForeignKey(Folder, on_delete=models.CASCADE, null=True, blank=True, related_name='files')
    filename = models.CharField(max_length=255)
    file_url = models.URLField(max_length=1000)
    file_path_in_storage = models.CharField(max_length=1000)
    size = models.BigIntegerField()
    file_type = models.CharField(max_length=100)
    is_public = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    share_token = models.CharField(max_length=100, unique=True, null=True, blank=True)

    # Advanced features
    is_starred = models.BooleanField(default=False)
    is_trashed = models.BooleanField(default=False)
    trashed_at = models.DateTimeField(null=True, blank=True)
    last_accessed = models.DateTimeField(null=True, blank=True)
    version = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.filename} - {self.user.username}"

    class Meta:
        ordering = ['-uploaded_at']

    @property
    def extension(self):
        return os.path.splitext(self.filename)[1].lower()

    @property
    def is_image(self):
        return self.extension in ['.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.bmp']

    @property
    def is_pdf(self):
        return self.extension == '.pdf'

    @property
    def is_video(self):
        return self.extension in ['.mp4', '.webm', '.ogg', '.mov']

    @property
    def is_audio(self):
        return self.extension in ['.mp3', '.wav', '.ogg', '.m4a']

    @property
    def is_document(self):
        return self.extension in ['.doc', '.docx', '.txt', '.rtf', '.odt']

    @property
    def is_spreadsheet(self):
        return self.extension in ['.xls', '.xlsx', '.csv']

    @property
    def icon_class(self):
        if self.is_image:
            return 'bi-file-earmark-image-fill text-success'
        elif self.is_pdf:
            return 'bi-file-earmark-pdf-fill text-danger'
        elif self.is_video:
            return 'bi-file-earmark-play-fill text-purple'
        elif self.is_audio:
            return 'bi-file-earmark-music-fill text-warning'
        elif self.is_document:
            return 'bi-file-earmark-word-fill text-primary'
        elif self.is_spreadsheet:
            return 'bi-file-earmark-spreadsheet-fill text-success'
        elif self.extension in ['.zip', '.rar', '.7z']:
            return 'bi-file-earmark-zip-fill text-warning'
        else:
            return 'bi-file-earmark-fill text-secondary'


class FileVersion(models.Model):
    """Tracks historical versions of a file."""
    file = models.ForeignKey(FileVault, on_delete=models.CASCADE, related_name='versions')
    version_number = models.PositiveIntegerField()
    file_url = models.URLField(max_length=1000)
    file_path_in_storage = models.CharField(max_length=1000)
    size = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    class Meta:
        ordering = ['-version_number']
        unique_together = ('file', 'version_number')

    def __str__(self):
        return f"{self.file.filename} v{self.version_number}"


class SharedFile(models.Model):
    """Tracks collaborative sharing of files with other users."""
    PERMISSION_CHOICES = [
        ('view', 'View Only'),
        ('edit', 'Can Edit'),
    ]
    file = models.ForeignKey(FileVault, on_delete=models.CASCADE, related_name='shared_with')
    shared_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='files_shared_by_me')
    shared_with = models.ForeignKey(User, on_delete=models.CASCADE, related_name='files_shared_with_me')
    permission = models.CharField(max_length=10, choices=PERMISSION_CHOICES, default='view')
    shared_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('file', 'shared_with')

    def __str__(self):
        return f"{self.file.filename} shared with {self.shared_with.username}"
