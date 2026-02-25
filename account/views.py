

# Create your views here.

# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny,IsAuthenticated
# from rest_framework.response import Response
# from rest_framework import status
# from .serializers import RegisterSerializer, UserSerializer
# from django.contrib.auth.models import User

# from django.contrib.auth import authenticate, login, logout
# from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

# @api_view(['POST'])
# @permission_classes([AllowAny])
# def register(request):
#     serializer = RegisterSerializer(data=request.data)
#     if serializer.is_valid():
#         user = serializer.save()
#         return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




# @api_view(['POST'])
# @permission_classes([AllowAny])
# def login_user(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     user = authenticate(username=username, password=password)
#     if not user:
#         return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)  
#     access = AccessToken.for_user(user)
#     refresh = RefreshToken.for_user(user)
#     return Response({
#         'user': UserSerializer(user).data,
#         'access': str(access),
#         'refresh': str(refresh),
#     }, status=status.HTTP_200_OK)

    

    
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def profile(request):
#     user = request.user
#     return Response(UserSerializer(user).data, status=status.HTTP_200_OK)



   

# accounts/views.py
from rest_framework import generics, permissions
from django.contrib.auth.models import User
from .serializers import RegisterSerializer, ProfileSerializer
from .models import Profile

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        # Returns the profile of the user making the request
        return self.request.user.profile
