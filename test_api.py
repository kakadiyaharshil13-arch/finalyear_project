import requests
import json

# Test the Flask API directly
def test_api():
    print("Testing Flask API...")
    
    # Test 1: Check if server is running
    try:
        response = requests.get('http://localhost:5001/api/analyze/methods')
        if response.status_code == 200:
            print("✅ Flask server is running")
            print("Available methods:", response.json())
        else:
            print(f"❌ Flask server error: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Flask server is not running or not accessible")
        return False
    
    # Test 2: Test analysis endpoint
    test_data = {
        "text": "Click here to verify your account immediately",
        "method": "hybrid"
    }
    
    try:
        response = requests.post('http://localhost:5001/api/analyze', 
                               json=test_data)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Analysis endpoint working")
            print("Response structure:")
            print(json.dumps(result, indent=2))
            
            # Check if the response has the expected structure
            if 'analysis' in result:
                print("✅ Response has 'analysis' key")
                analysis = result['analysis']
                required_keys = ['method', 'riskLevel', 'riskScore', 'isPhishing']
                missing_keys = [key for key in required_keys if key not in analysis]
                if missing_keys:
                    print(f"❌ Missing keys in analysis: {missing_keys}")
                else:
                    print("✅ Analysis has all required keys")
            else:
                print("❌ Response missing 'analysis' key")
        else:
            print(f"❌ Analysis endpoint error: {response.status_code}")
            print("Error:", response.text)
    except Exception as e:
        print(f"❌ Analysis test failed: {e}")

if __name__ == "__main__":
    test_api()