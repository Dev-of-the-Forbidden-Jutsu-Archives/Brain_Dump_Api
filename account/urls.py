





from django.urls import path
# from account.views import login_user, profile, register
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import RegisterView, ProfileView



urlpatterns = [

    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register'),
    
    # Profile (Read and Update)
    path('profile/', ProfileView.as_view(), name='profile'),

    # path('register/', register, name='register'),
    # path('login/', login_user, name='login'),
    # path('profile/', profile, name='profile'),
    ]

