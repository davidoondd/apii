import requests
import json

# Test authentication with proper token handling
def test_auth_flow():
    print("🔐 Testing RPS CRM Authentication Flow")
    
    # Step 1: Get JWT token directly
    print("\n1️⃣ Generating JWT token...")
    import django
    from django.conf import settings
    import os
    
    # Set up Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')
    django.setup()
    
    from django.contrib.auth import authenticate
    from rest_framework_simplejwt.tokens import RefreshToken
    
    # Authenticate and get token
    user = authenticate(username='admin', password='admin123')
    if not user:
        print("❌ Authentication failed")
        return
    
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    print(f"✅ JWT Token: {access_token[:50]}...")
    
    # Step 2: Test login API
    print("\n2️⃣ Testing login API...")
    login_data = {
        "username": "admin",
        "password": "admin123",
        "email": "admin@rpscrm.ma"
    }
    
    response = requests.post("http://127.0.0.1:8000/api/v1/auth/login/", json=login_data)
    print(f"Login API Status: {response.status_code}")
    print(f"Login API Response: {response.text[:200]}...")
    
    # Step 3: Test API endpoints with manual token
    print("\n3️⃣ Testing API endpoints with JWT token...")
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # Test companies
    response = requests.get("http://127.0.0.1:8000/api/v1/crm/companies/", headers=headers)
    print(f"Companies API Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Companies: {len(data.get('results', []))} found")
    else:
        print(f"❌ Companies: {response.text[:100]}...")
    
    # Test users
    response = requests.get("http://127.0.0.1:8000/api/users/users/", headers=headers)
    print(f"Users API Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Users: {len(data.get('results', []))} found")
    else:
        print(f"❌ Users: {response.text[:100]}...")

if __name__ == "__main__":
    test_auth_flow()
