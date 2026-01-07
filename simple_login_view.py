from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone

class SimpleLoginView(APIView):
    """
    Simple login view for testing
    """
    permission_classes = []  # Allow unauthenticated access
    
    def post(self, request):
        """
        Simple authentication without MFA
        """
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email', '')
        
        if not username or not password:
            return Response({
                'error': 'Missing credentials',
                'message': 'Username and password are required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Authenticate user
        user = authenticate(username=username, password=password)
        
        if not user:
            return Response({
                'error': 'Invalid credentials',
                'message': 'Username or password is incorrect'
            }, status=status.HTTP_401_UNAUTHORIZED)
        
        if not user.is_active:
            return Response({
                'error': 'Account disabled',
                'message': 'Your account has been disabled'
            }, status=status.HTTP_403_FORBIDDEN)
        
        # Update user login info
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])
        
        # Create JWT tokens
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)
        
        # Return success response
        return Response({
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'role': getattr(user, 'role', 'user')
            },
            'message': 'Login successful'
        }, status=status.HTTP_200_OK)
