from django.contrib import admin
from django.urls import path
from .views import *
app_name="app"

urlpatterns = [
    path('', index, name="index"),
    path('liste-notes' , listeNotes, name="listeNotes"),
    path('create-note',CreateNote,name="CreateNote"),
    path('update-note/<int:pk>/',UpdateNote, name="UpdateNote"),
    path('delete-note/<int:pk>/', DeleteNote, name="DeleteNote"),
]