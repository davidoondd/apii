import requests
import json

# Test simple login API
url = "http://localhost:8001/api/auth/simple-login/"
headers = {"Content-Type": "application/json"}
data = {
    "username": "admin",
    "password": "admin", 
    "email": "admin@rpscrm.ma"
}

print("Testing SIMPLE login API...")
print(f"URL: {url}")
print(f"Data: {json.dumps(data, indent=2)}")

try:
    response = requests.post(url, headers=headers, json=data, timeout=10)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Login successful!")
        print(f"Access Token: {result.get('access_token', 'N/A')[:50]}...")
        print(f"User: {result.get('user', {}).get('username', 'N/A')}")
    else:
        print("❌ Login failed")
        
except requests.exceptions.RequestException as e:
    print(f"❌ Request failed: {e}")
