from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login, logout

from django.shortcuts import render, redirect

# Create your views here.

class SignUpView(CreateView):
    model = User
    template_name='users/signup.html'
    fields =["username", "email", "password"]
    success_url= reverse_lazy('room-list')
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)  # Loguea al usuario automáticamente
        return super().form_valid(form)

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True
    next_page = reverse_lazy('room-list') 

def user_logout_view(request):
    logout(request)
    return redirect("login")

class UserProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "users/user_profile.html"
    context_object_name = "user"

class UserUpdateView(LoginRequiredMixin, UpdateView):
    model: User
    template_name = "users/user_update_profile.html"
    fields = ["first_name", "last_name"]
    context_object_name = "form"
    def get_queryset(self):
        # Solo permite actualizar el usuario logueado
        return User.objects.filter(id=self.request.user.id)
    def get_success_url(self):
        return reverse_lazy("profile", kwargs={"pk": self.request.user.pk})
    
class UserDeleteView(LoginRequiredMixin, DeleteView):
    model = User
    template_name = "users/user_delete_profile.html"
    success_url = reverse_lazy("login")
