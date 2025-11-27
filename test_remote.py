#!/usr/bin/env python
"""
Remote endpoint tester for deployed LLM Quiz Solver
"""
import requests
import json
import sys
import time
from urllib.parse import urljoin

def test_endpoint(base_url, email, secret, quiz_url):
    """Test the deployed /solve endpoint"""
    
    if not base_url.startswith("http"):
        base_url = f"https://{base_url}"
    
    endpoint = urljoin(base_url, "/solve")
    
    print(f"Testing endpoint: {endpoint}")
    print(f"Email: {email}")
    print(f"Secret: {secret}")
    print(f"Quiz URL: {quiz_url}")
    print("-" * 80)
    
    payload = {
        "email": email,
        "secret": secret,
        "url": quiz_url
    }
    
    try:
        print("Sending request...")
        start = time.time()
        response = requests.post(endpoint, json=payload, timeout=200)
        elapsed = time.time() - start
        
        print(f"Response Status: {response.status_code}")
        print(f"Response Time: {elapsed:.2f} seconds")
        print("-" * 80)
        
        try:
            data = response.json()
            print("Response Body:")
            print(json.dumps(data, indent=2))
            
            # Analyze results
            if response.status_code == 200:
                if "steps" in data:
                    print("-" * 80)
                    print(f"✓ SUCCESS: Completed {len(data['steps'])} quiz step(s)")
                    for i, step in enumerate(data['steps'], 1):
                        result = step.get("submit_response", {})
                        correct = result.get("correct", "?")
                        reason = result.get("reason", "")
                        print(f"  Step {i}: correct={correct}, reason={reason}")
                else:
                    print("✗ Unexpected response format")
            elif response.status_code == 403:
                print("✗ FAILED: Incorrect secret")
            elif response.status_code == 400:
                print("✗ FAILED: Bad request")
            else:
                print(f"✗ FAILED: HTTP {response.status_code}")
                
        except json.JSONDecodeError:
            print("Response (raw):")
            print(response.text)
            
    except requests.exceptions.Timeout:
        print("✗ TIMEOUT: Request took longer than 200 seconds")
    except requests.exceptions.ConnectionError as e:
        print(f"✗ CONNECTION ERROR: Cannot reach {endpoint}")
        print(f"  Details: {str(e)}")
    except Exception as e:
        print(f"✗ ERROR: {type(e).__name__}: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_remote.py <endpoint_url> [email] [secret] [quiz_url]")
        print()
        print("Example:")
        print("  python test_remote.py https://your-app.railway.app")
        print("  python test_remote.py https://your-app.railway.app 22f3002140@ds.study.iitm.ac.in secret https://tds-llm-analysis.s-anand.net/demo")
        print()
        print("Default values:")
        print("  email: 22f3002140@ds.study.iitm.ac.in")
        print("  secret: secret")
        print("  quiz_url: https://tds-llm-analysis.s-anand.net/demo")
        sys.exit(1)
    
    endpoint = sys.argv[1]
    email = sys.argv[2] if len(sys.argv) > 2 else "22f3002140@ds.study.iitm.ac.in"
    secret = sys.argv[3] if len(sys.argv) > 3 else "secret"
    quiz_url = sys.argv[4] if len(sys.argv) > 4 else "https://tds-llm-analysis.s-anand.net/demo"
    
    test_endpoint(endpoint, email, secret, quiz_url)
