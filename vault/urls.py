from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/folder/<int:folder_id>/', views.dashboard, name='dashboard_with_folder'),
    path('signup/', views.signup, name='signup'),

    # File operations
    path('upload/', views.upload_file, name='upload_file'),
    path('delete/<int:file_id>/', views.delete_file, name='delete_file'),
    path('download/<int:file_id>/', views.download_file, name='download_file'),
    path('preview/<int:file_id>/', views.preview_file, name='preview_file'),
    path('toggle-star/<int:file_id>/', views.toggle_star, name='toggle_star'),

    # Folder operations
    path('folder/create/', views.create_folder, name='create_folder'),
    path('folder/delete/<int:folder_id>/', views.delete_folder, name='delete_folder'),

    # Advanced pages
    path('recent/', views.recent_files, name='recent'),
    path('starred/', views.starred_files, name='starred'),
    path('trash/', views.trash_view, name='trash'),
    path('shared/', views.shared_with_me, name='shared'),
    path('analytics/', views.storage_analytics, name='analytics'),

    # Trash operations
    path('restore/<int:file_id>/', views.restore_file, name='restore_file'),
    path('permanent-delete/<int:file_id>/', views.permanent_delete, name='permanent_delete'),
    path('empty-trash/', views.empty_trash, name='empty_trash'),

    # Versioning
    path('versions/<int:file_id>/', views.file_versions, name='file_versions'),

    # Sharing
    path('share-with/<int:file_id>/', views.share_file_with_user, name='share_file_with_user'),
    path('s/<str:token>/', views.share_file, name='share_file'),
]
