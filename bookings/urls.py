from django.urls import path
from . import views
from .views import  BookingCreateView, BookingListView, BookingUpdateView, BookingDeleteView, BookingDetailView



urlpatterns = [
    path('create/', BookingCreateView.as_view(), name='booking-create'),
    path('list/', BookingListView.as_view(), name='booking-list' ),
    path('<int:pk>/update/', BookingUpdateView.as_view(), name='booking-update'),
    path('<int:pk>/delete/', BookingDeleteView.as_view(), name='booking-delete'),
    path('<int:pk>/', BookingDetailView.as_view(), name='booking-detail')
]