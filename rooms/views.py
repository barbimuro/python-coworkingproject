from django.http import HttpResponse
from .models import Room
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin



# Create your views here.

def home_view(request):
    return HttpResponse("Welcome to the Bookings app!")

class RoomsListView( ListView):
    model = Room
    template_name = "rooms/room_list.html"
    context_object_name = "ROOMSI"


class RoomDetailView( DetailView):
    model = Room
    template_name = "rooms/room_detail.html"
    context_object_name = "ROOM"


class RoomDeleteView(LoginRequiredMixin, DeleteView):
    model = Room
    template_name = "rooms/room_confirm_delete.html"
    success_url = reverse_lazy("room-list")


class RoomUpdateView(LoginRequiredMixin, UpdateView):
    model = Room
    template_name = "rooms/room_form.html"
    fields = ["name", "location", "capacity", "description"]
    context_object_name = "ROOM"
    success_url = reverse_lazy("room-list")


class RoomCreateView(LoginRequiredMixin, CreateView):
    model = Room
    template_name = "rooms/room_form.html"
    fields = ["name", "location", "capacity", "description"]
    success_url = reverse_lazy("room-list")