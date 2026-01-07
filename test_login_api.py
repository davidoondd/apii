import requests
import json

# Test login API directly
url = "http://localhost:8001/api/auth/login/"
headers = {"Content-Type": "application/json"}
data = {
    "username": "admin",
    "password": "admin", 
    "email": "admin@rpscrm.ma"
}

print("Testing login API...")
print(f"URL: {url}")
print(f"Data: {json.dumps(data, indent=2)}")

try:
    response = requests.post(url, headers=headers, json=data, timeout=10)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        print("✅ Login successful!")
    else:
        print("❌ Login failed")
        
except requests.exceptions.RequestException as e:
    print(f"❌ Request failed: {e}")
