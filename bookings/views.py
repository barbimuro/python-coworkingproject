from .models import Booking
from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import IntegrityError
from .forms import BookingForm


# Create your views here.

class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'bookings/booking_form.html'
    #fields = ['room', 'date', 'start_time', 'end_time']
    success_url = reverse_lazy('room-list')
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
    def form_valid(self, form):
        try:
            form.instance.user = self.request.user
            return super().form_valid(form)
        except IntegrityError:
            form.add_error(None, "please select a valid room")
            return self.form_invalid(form)

class BookingListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = "bookings/booking_list.html"
    context_object_name = "BOOKINGS"
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
    
class BookingUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Booking
    template_name = 'bookings/booking_form.html'
    fields = ['room', 'date', 'start_time', 'end_time']
    success_url = reverse_lazy('booking-list')
    def test_func(self):
        booking = self.get_object()
        return self.request.user == booking.user

class BookingDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Booking
    template_name = "bookings/booking_confirm_delete.html"
    success_url = reverse_lazy('booking-list')
    def test_func(self):
        booking = self.get_object()
        return self.request.user == booking.user

class BookingDetailView(LoginRequiredMixin, DetailView):
    model = Booking
    template_name = "bookings/booking_detail.html"
    context_object_name = "BOOKING"
    

    
