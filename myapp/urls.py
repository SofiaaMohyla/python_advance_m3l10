from django.urls import path
from . import views

urlpatterns = [
    path("", views.PhotoListView.as_view(), name="list"),
    path("upload/", views.PhotoCreateView.as_view(), name="upload"),

    path("photo/<int:pk>/", views.PhotoDetailView.as_view(), name="detail"),
    path("photo/<int:pk>/edit/", views.PhotoUpdateView.as_view(), name="edit"),
    path("photo/<int:pk>/delete/", views.PhotoDeleteView.as_view(), name="delete"),
]
