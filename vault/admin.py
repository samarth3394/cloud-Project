from django.contrib import admin
from .models import FileVault, Folder, FileVersion, SharedFile


@admin.register(Folder)
class FolderAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'parent', 'created_at')
    list_filter = ('user',)
    search_fields = ('name',)


@admin.register(FileVault)
class FileVaultAdmin(admin.ModelAdmin):
    list_display = ('filename', 'user', 'folder', 'size', 'version', 'is_starred', 'is_trashed', 'uploaded_at')
    list_filter = ('user', 'is_starred', 'is_trashed', 'is_public')
    search_fields = ('filename',)
    readonly_fields = ('share_token',)


@admin.register(FileVersion)
class FileVersionAdmin(admin.ModelAdmin):
    list_display = ('file', 'version_number', 'size', 'created_at', 'created_by')
    list_filter = ('created_by',)


@admin.register(SharedFile)
class SharedFileAdmin(admin.ModelAdmin):
    list_display = ('file', 'shared_by', 'shared_with', 'permission', 'shared_at')
    list_filter = ('permission', 'shared_by')
