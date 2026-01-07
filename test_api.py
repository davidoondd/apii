import requests
import json

# Base URL
BASE_URL = "http://127.0.0.1:8000/api/v1"

# Test login
def test_login():
    login_data = {
        "username": "admin",
        "password": "admin123",
        "email": "admin@rpscrm.ma"
    }
    
    response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        if 'access' in data:
            print("✅ Login successful!")
            return data['access']
        else:
            print("❌ Login failed - no token in response")
    else:
        print("❌ Login failed")
    
    return None

# Test companies endpoint
def test_companies(token):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    response = requests.get(f"{BASE_URL}/crm/companies/", headers=headers)
    
    print(f"\nCompanies API Status: {response.status_code}")
    if response.status_code == 200:
        companies = response.json()
        print(f"✅ Found {len(companies.get('results', []))} companies")
        for company in companies.get('results', [])[:3]:
            print(f"  - {company['name']} ({company['sector']})")
    else:
        print(f"❌ Failed: {response.text}")

# Test users endpoint
def test_users(token):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    response = requests.get(f"{BASE_URL}/users/", headers=headers)
    
    print(f"\nUsers API Status: {response.status_code}")
    if response.status_code == 200:
        users = response.json()
        print(f"✅ Found {len(users.get('results', []))} users")
        for user in users.get('results', [])[:5]:
            print(f"  - {user['username']} ({user.get('role', 'N/A')})")
    else:
        print(f"❌ Failed: {response.text}")

if __name__ == "__main__":
    print("🚀 Testing RPS CRM APIs...")
    
    # Test login
    token = test_login()
    
    if token:
        # Test endpoints
        test_companies(token)
        test_users(token)
        
        print("\n✅ API testing completed!")
    else:
        print("\n❌ Cannot test endpoints without authentication token")
