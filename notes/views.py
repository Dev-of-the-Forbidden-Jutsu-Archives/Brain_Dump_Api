
from django.shortcuts import render

# Create your views here.
# notes/views.py
from rest_framework import generics, permissions
from .models import Note
from .serializers import NoteSerializer
from rest_framework import filters

class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated] # Must have a valid JWT!

    # 1. Turn on the Search and Ordering engines
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]

    # 2. Define which fields the user can search text for
    search_fields = ['title', 'content']

    # 3. Define which fields the user can sort the results by
    ordering_fields = ['created_at', 'updated_at', 'title']
    
    # (Optional) Set a default ordering so the newest notes always appear first
    ordering = ['-created_at']

    # 1. SECURITY: Only return notes that belong to the logged-in user
    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

    # 2. SECURITY: When creating a note, automatically attach the logged-in user
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    # SECURITY: Ensure they can only view/edit/delete THEIR OWN notes
    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)