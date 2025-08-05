#!/usr/bin/env python3
"""
Simple test script to verify the document query system is working correctly.
"""

import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_single_query():
    """Test a single query to verify the system is working."""
    
    # API endpoint
    url = "http://localhost:8000/api/v1/hackrx/run"
    
    # Get auth token
    auth_token = os.getenv("HACKRX_AUTH_TOKEN")
    if not auth_token:
        print("❌ HACKRX_AUTH_TOKEN not found in environment variables")
        return
    
    # Headers
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    }
    
    # Test payload with a simple question
    payload = {
        "documents": "https://hackrx.blob.core.windows.net/assets/Arogya%20Sanjeevani%20Policy%20-%20CIN%20-%20U10200WB1906GOI001713%201.pdf?sv=2023-01-03&st=2025-07-21T08%3A29%3A02Z&se=2025-09-22T08%3A29%3A00Z&sr=b&sp=r&sig=nzrz1K9Iurt%2BBXom%2FB%2BMPTFMFP3PRnIvEsipAX10Ig4%3D",
        "questions": [
            "What is the co-payment percentage for insured persons aged 75 years or below?"
        ]
    }
    
    try:
        print("🚀 Testing single query...")
        print(f"Question: {payload['questions'][0]}")
        
        response = requests.post(url, json=payload, headers=headers, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print(f"Answer: {result['answers'][0]}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    test_single_query()
