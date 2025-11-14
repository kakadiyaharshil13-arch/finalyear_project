import requests
import json

# Test the specific URL that was showing as safe but should be phishing
test_url = "nobell.it/70ffb52d079109dca5664cce6f317373782/login.SkyPe.com/en/cgi-bin/verification/login/70ffb52d079109dca5664cce6f317373/index.php?cmd=_profile-ach&outdated_page_tmpl=p/gen/failed-to-load&nav=0.5.1&login_access=1322408526"

print("Testing enhanced phishing detection...")
print(f"Test URL: {test_url[:80]}...")

# Test with the new test endpoint
try:
    response = requests.post('http://localhost:5001/api/analyze/test', 
                           json={'url': test_url})
    
    if response.status_code == 200:
        data = response.json()
        print("\n=== TEST RESULTS ===")
        print(f"Expected: {data['expected']}")
        print("\nHeuristic Analysis:")
        heuristic = data['results']['heuristic']
        if heuristic:
            print(f"  Is Phishing: {heuristic['is_phishing']}")
            print(f"  Confidence: {heuristic['confidence']:.2f}")
            print(f"  Score: {heuristic['score']:.2f}")
        
        print("\nBERT Analysis:")
        bert = data['results']['bert']
        if bert:
            print(f"  Is Phishing: {bert['is_phishing']}")
            print(f"  Confidence: {bert['confidence']:.2f}")
        else:
            print("  BERT model not available")
        
        print("\nHybrid Analysis:")
        hybrid = data['results']['hybrid']
        if hybrid:
            print(f"  Is Phishing: {hybrid['is_phishing']}")
            print(f"  Confidence: {hybrid['confidence']:.2f}")
            print(f"  Score: {hybrid['score']:.2f}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
        
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to Flask server. Make sure it's running on port 5001.")
except Exception as e:
    print(f"Error: {e}")

# Also test with the regular analyze endpoint
print("\n" + "="*50)
print("Testing with regular analyze endpoint...")

try:
    response = requests.post('http://localhost:5001/api/analyze', 
                           json={'text': test_url, 'method': 'hybrid'})
    
    if response.status_code == 200:
        data = response.json()
        print("Regular Analysis Result:")
        print(f"  Is Phishing: {data['is_phishing']}")
        print(f"  Confidence: {data['confidence']:.2f}")
        print(f"  Method Used: {data['method_used']}")
        if 'score' in data:
            print(f"  Score: {data['score']:.2f}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
        
except Exception as e:
    print(f"Error: {e}")