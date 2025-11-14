import requests
import json

# Test the specific URL that was showing as safe but should be phishing
test_url = "nobell.it/70ffb52d079109dca5664cce6f317373782/login.SkyPe.com/en/cgi-bin/verification/login/70ffb52d079109dca5664cce6f317373/index.php?cmd=_profile-ach&outdated_page_tmpl=p/gen/failed-to-load&nav=0.5.1&login_access=1322408526"

print("Testing enhanced phishing detection...")
print(f"Test URL: {test_url[:100]}...")

# Test all three methods
methods = ['heuristic', 'bert', 'hybrid']

for method in methods:
    print(f"\n=== {method.upper()} METHOD ===")
    try:
        response = requests.post('http://localhost:5001/api/analyze', 
                               json={'text': test_url, 'method': method})
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
        else:
            print(f"Error {response.status_code}: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Flask server.")
        break
    except Exception as e:
        print(f"Error: {e}")

print(f"\nExpected: This URL should be detected as PHISHING because:")
print("- It contains 'login.SkyPe.com' (brand impersonation)")
print("- It has suspicious random hash patterns") 
print("- It mimics a legitimate login page structure")