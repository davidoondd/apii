from django.contrib.auth import authenticate
from apps.users.models import User

# Test basic Django authentication
print("Testing basic Django authentication...")
user = authenticate(username='admin', password='admin123')
if user:
    print(f"✅ Django auth successful: {user.username}")
else:
    print("❌ Django auth failed")

# Test JWT token generation
if user:
    from rest_framework_simplejwt.tokens import RefreshToken
    refresh = RefreshToken.for_user(user)
    access_token = refresh.access_token
    print(f"✅ JWT tokens generated")
    print(f"   Access token: {str(access_token)[:50]}...")
    print(f"   Refresh token: {str(refresh)[:50]}...")
else:
    print("❌ Cannot generate JWT tokens")
