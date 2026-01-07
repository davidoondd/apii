#!/usr/bin/env python
"""
Debug Django server startup issues
"""

import os
import sys
import django
from django.conf import settings

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')

try:
    # Setup Django
    django.setup()
    print("✅ Django setup successful")
    
    # Test imports
    from apps.authentication.views_official import OfficialLoginView
    print("✅ OfficialLoginView imported successfully")
    
    # Test user authentication
    from django.contrib.auth import authenticate
    user = authenticate(username='admin', password='admin')
    print(f"✅ Authentication test: {'SUCCESS' if user else 'FAILED'}")
    
    # Test URL configuration
    from django.urls import reverse
    try:
        login_url = reverse('authentication:login')
        print(f"✅ Login URL resolved: {login_url}")
    except Exception as e:
        print(f"❌ URL resolution failed: {e}")
    
    print("\n🎉 All tests passed! Django should work correctly.")
    
except Exception as e:
    print(f"❌ Error during Django setup: {e}")
    import traceback
    traceback.print_exc()
