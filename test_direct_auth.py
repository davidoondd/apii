import django
from django.conf import settings
import os

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')
django.setup()

from apps.authentication.views import LoginView
from rest_framework.test import APIRequestFactory
from rest_framework.request import Request

def test_direct_login():
    """Test login view directly"""
    print("🔐 Testing Login View Directly")
    
    # Create request
    factory = APIRequestFactory()
    django_request = factory.post('/login/', 
        {'username': 'admin', 'password': 'admin123', 'email': 'admin@rpscrm.ma'},
        format='json'
    )
    
    # Convert to DRF Request
    request = Request(django_request)
    
    # Create view instance
    view = LoginView()
    view.format_kwarg = None
    
    # Call post method
    try:
        response = view.post(request)
        print(f"✅ Response Status: {response.status_code}")
        print(f"✅ Response Data: {response.data}")
        
        if response.status_code == 200:
            print(f"✅ Login successful!")
            token = response.data.get('access_token')
            if token:
                print(f"✅ Token generated: {token[:50]}...")
                test_api_with_token(token)
        else:
            print(f"❌ Login failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

def test_api_with_token(token):
    """Test API with token"""
    print(f"\n🌐 Testing API with Token")
    
    import requests
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Test companies
    response = requests.get("http://127.0.0.1:8000/api/v1/crm/companies/", headers=headers)
    print(f"Companies Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Companies: {len(data.get('results', []))} found")
    else:
        print(f"❌ Companies Error: {response.text[:100]}")

if __name__ == "__main__":
    test_direct_login()
