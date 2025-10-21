from django.urls import path

from .views import SignUpView, CustomLoginView, user_logout_view, UserProfileView, UserUpdateView, UserDeleteView



urlpatterns = [
   path('signup/', SignUpView.as_view(), name='signup' ),
   path('login/', CustomLoginView.as_view(), name='login' ),
   path('logout/', user_logout_view, name='logout'),
   path('<int:pk>/', UserProfileView.as_view(), name='profile'),
   path('<int:pk>/update', UserUpdateView.as_view(), name='user-update'),
   path('<int:pk>/delete', UserDeleteView.as_view(), name='user-delete')
]