import requests
import json

# Test report submission after database migration
def test_report_submission():
    print("Testing report submission...")
    
    test_report = {
        "scamType": "UPI Fraud",
        "description": "Test scam report with suspicious URL",
        "url": "nobell.it/suspicious-path",
        "phoneNumber": "+1234567890",
        "reporter": "Phone/SMS: +1234567890",
        "userId": "test-user",
        "riskLevel": "high",
        "location": "Test Location"
    }
    
    try:
        response = requests.post('http://localhost:5001/api/report', 
                               json=test_report)
        
        if response.status_code == 201:
            result = response.json()
            print("✅ Report submitted successfully!")
            print("Response:", json.dumps(result, indent=2))
            return True
        else:
            print(f"❌ Report submission failed: {response.status_code}")
            print("Error:", response.text)
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask server")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    test_report_submission()