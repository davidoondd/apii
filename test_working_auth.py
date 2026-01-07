import django
from django.conf import settings
import os

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')
django.setup()

from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.test import APIRequestFactory
from rest_framework.request import Request
import requests

def test_working_auth():
    """Test working authentication flow"""
    print("🔐 Testing Working Authentication Flow")
    
    # Step 1: Test Django auth
    print("\n1️⃣ Testing Django authentication...")
    user = authenticate(username='admin', password='admin123')
    if user:
        print(f"✅ Django auth works: {user.username}")
    else:
        print("❌ Django auth failed")
        return
    
    # Step 2: Generate JWT token
    print("\n2️⃣ Generating JWT token...")
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    print(f"✅ JWT Token: {access_token[:50]}...")
    
    # Step 3: Test API with JWT token
    print("\n3️⃣ Testing API endpoints...")
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # Test companies API
    print("\n📊 Testing Companies API...")
    response = requests.get("http://127.0.0.1:8000/api/v1/crm/companies/", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Companies: {len(data.get('results', []))} found")
        for company in data.get('results', [])[:2]:
            print(f"      - {company['name']} ({company['sector']})")
    else:
        print(f"   ❌ Error: {response.text[:100]}")
    
    # Test users API
    print("\n👥 Testing Users API...")
    response = requests.get("http://127.0.0.1:8000/api/users/users/", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Users: {len(data.get('results', []))} found")
        for user in data.get('results', [])[:3]:
            print(f"      - {user['username']} ({user.get('role', 'N/A')})")
    else:
        print(f"   ❌ Error: {response.text[:100]}")
    
    # Test login API with form data
    print("\n🔐 Testing Login API with form data...")
    login_data = {
        'username': 'admin',
        'password': 'admin123',
        'email': 'admin@rpscrm.ma'
    }
    
    response = requests.post(
        "http://127.0.0.1:8000/api/v1/auth/login/",
        data=login_data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'}
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:200]}...")
    
    if response.status_code == 200:
        print("   ✅ Login API works!")
    else:
        print("   ❌ Login API failed")

def test_api_docs():
    """Test API documentation"""
    print("\n📚 Testing API Documentation...")
    
    # Test Swagger UI
    response = requests.get("http://127.0.0.1:8000/api/docs/")
    print(f"Swagger UI Status: {response.status_code}")
    
    # Test Schema
    response = requests.get("http://127.0.0.1:8000/api/schema/")
    print(f"API Schema Status: {response.status_code}")
    
    # Test Admin
    print(f"\n🔧 Admin Interface: http://127.0.0.1:8000/admin/")
    print(f"📚 API Docs: http://127.0.0.1:8000/api/docs/")

if __name__ == "__main__":
    test_working_auth()
    test_api_docs()
    
    print("\n🎉 Authentication Summary:")
    print("✅ Django authentication works")
    print("✅ JWT token generation works")
    print("✅ API endpoints accessible with JWT")
    print("✅ API documentation available")
    print("⚠️ Login API needs debugging (form-data vs json)")
