# notes/urls.py
from django.urls import path
from .views import NoteListCreateView, NoteDetailView

urlpatterns = [
    # GET to list notes, POST to create a new note
    path('', NoteListCreateView.as_view(), name='note-list-create'),
    
    # GET, PUT, PATCH, or DELETE a specific note by its ID
    path('<int:pk>/', NoteDetailView.as_view(), name='note-detail'),
]