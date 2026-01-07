import requests
import json

def test_simple_login():
    """Test login with the actual login API"""
    print("🔐 Testing Simple Login API")
    
    # Test login API directly
    login_data = {
        "username": "admin",
        "password": "admin123",
        "email": "admin@rpscrm.ma"
    }
    
    print(f"\n📤 Sending login request...")
    print(f"   URL: http://127.0.0.1:8000/api/v1/auth/login/")
    print(f"   Data: {login_data}")
    
    response = requests.post(
        "http://127.0.0.1:8000/api/v1/auth/login/", 
        json=login_data,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"\n📥 Response Status: {response.status_code}")
    print(f"📥 Response Body: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n✅ Login successful!")
        print(f"   Access Token: {data.get('access_token', 'N/A')[:50]}...")
        print(f"   User: {data.get('user', {}).get('username', 'N/A')}")
        
        # Test API with returned token
        token = data.get('access_token')
        if token:
            test_api_endpoints(token)
    else:
        print(f"\n❌ Login failed")
        
        # Try to debug the issue
        print(f"\n🔍 Debugging authentication...")
        debug_auth()

def test_api_endpoints(token):
    """Test API endpoints with valid token"""
    print(f"\n🌐 Testing API Endpoints")
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Test companies
    print(f"\n📊 Testing Companies API...")
    response = requests.get("http://127.0.0.1:8000/api/v1/crm/companies/", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        companies = response.json()
        print(f"   ✅ Found {len(companies.get('results', []))} companies")
        for company in companies.get('results', [])[:2]:
            print(f"      - {company['name']}")
    else:
        print(f"   ❌ Error: {response.text[:100]}")
    
    # Test users
    print(f"\n👥 Testing Users API...")
    response = requests.get("http://127.0.0.1:8000/api/users/users/", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        users = response.json()
        print(f"   ✅ Found {len(users.get('results', []))} users")
        for user in users.get('results', [])[:3]:
            print(f"      - {user['username']} ({user.get('role', 'N/A')})")
    else:
        print(f"   ❌ Error: {response.text[:100]}")

def debug_auth():
    """Debug authentication issues"""
    import django
    from django.conf import settings
    import os
    
    # Set up Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')
    django.setup()
    
    from django.contrib.auth import authenticate
    
    print(f"   Testing Django auth...")
    user = authenticate(username='admin', password='admin123')
    if user:
        print(f"   ✅ Django auth works: {user.username}")
        print(f"   User active: {user.is_active}")
        print(f"   User role: {user.role}")
    else:
        print(f"   ❌ Django auth failed")

if __name__ == "__main__":
    test_simple_login()
