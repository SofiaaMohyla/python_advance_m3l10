from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

from .models import Photo
from .forms import PhotoForm


class PhotoListView(ListView):
    model = Photo
    template_name = "gallery/list.html"
    context_object_name = "photos"
    ordering = ["-created_at"]

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["form"] = PhotoForm()
        return ctx


class PhotoCreateView(SuccessMessageMixin, CreateView):
    model = Photo
    form_class = PhotoForm
    template_name = "gallery/list.html"
    success_url = reverse_lazy("list")
    success_message = "Фото успішно завантажено ✅"

    def form_invalid(self, form):
        messages.error(self.request, "Помилка завантаження. Перевірте форму.")
        photos = Photo.objects.all().order_by("-created_at")
        return render(self.request, "gallery/list.html", {"photos": photos, "form": form})


class PhotoDetailView(DetailView):
    model = Photo
    template_name = "gallery/detail.html"
    context_object_name = "photo"


class PhotoUpdateView(SuccessMessageMixin, UpdateView):
    model = Photo
    form_class = PhotoForm
    template_name = "gallery/form.html"
    success_message = "Фото оновлено ✅"

    def get_success_url(self):
        return reverse_lazy("detail", kwargs={"pk": self.object.pk})


class PhotoDeleteView(DeleteView):
    model = Photo
    template_name = "gallery/confirm_delete.html"
    success_url = reverse_lazy("list")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Фото видалено 🗑️")
        return super().delete(request, *args, **kwargs)
