

from django.urls import path

from . import views
from .views import RoomsListView, RoomDetailView, RoomDeleteView, RoomUpdateView, RoomCreateView


urlpatterns = [
    path("", RoomsListView.as_view(), name="room-list"),
    path('<int:pk>/', RoomDetailView.as_view(), name='room-detail'),
    path('<int:pk>/delete/', RoomDeleteView.as_view(), name='room-delete'),
    path('<int:pk>/update/', RoomUpdateView.as_view(), name='room-update'),
    path('create/', RoomCreateView.as_view(), name='room-create'),
]