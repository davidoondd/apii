import requests
import json

# Get JWT token manually
def get_jwt_token():
    # First, let's create a simple test to bypass the login view
    import django
    from django.conf import settings
    import os
    
    # Set up Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')
    django.setup()
    
    from django.contrib.auth import authenticate
    from rest_framework_simplejwt.tokens import RefreshToken
    
    # Authenticate user
    user = authenticate(username='admin', password='admin123')
    if not user:
        print("❌ Authentication failed")
        return None
    
    # Generate tokens
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    
    print(f"✅ Generated JWT token: {access_token[:50]}...")
    return access_token

# Test API with manual token
def test_api_with_token():
    token = get_jwt_token()
    if not token:
        return
    
    BASE_URL = "http://127.0.0.1:8000/api/v1"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Test companies endpoint
    print("\n🔍 Testing companies API...")
    response = requests.get(f"{BASE_URL}/crm/companies/", headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        companies = response.json()
        print(f"✅ Found {len(companies.get('results', []))} companies")
        for company in companies.get('results', [])[:3]:
            print(f"  - {company['name']} ({company['sector']})")
    else:
        print(f"❌ Failed: {response.text}")
    
    # Test users endpoint (corrected URL)
    print("\n🔍 Testing users API...")
    response = requests.get("http://127.0.0.1:8000/api/users/users/", headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        users = response.json()
        print(f"✅ Found {len(users.get('results', []))} users")
        for user in users.get('results', [])[:5]:
            print(f"  - {user['username']} ({user.get('role', 'N/A')})")
    else:
        print(f"❌ Failed: {response.text}")

if __name__ == "__main__":
    test_api_with_token()
