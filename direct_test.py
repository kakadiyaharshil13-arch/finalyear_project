import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'Backend'))

from app.ml_service import PhishingDetector

# Test the specific URL that was showing as safe but should be phishing
test_url = "nobell.it/70ffb52d079109dca5664cce6f317373782/login.SkyPe.com/en/cgi-bin/verification/login/70ffb52d079109dca5664cce6f317373/index.php?cmd=_profile-ach&outdated_page_tmpl=p/gen/failed-to-load&nav=0.5.1&login_access=1322408526"

print("Testing enhanced phishing detection directly...")
print(f"Test URL: {test_url[:100]}...")

# Initialize the detector
detector = PhishingDetector()

# Test all three methods
methods = ['heuristic', 'bert', 'hybrid']

for method in methods:
    print(f"\n=== {method.upper()} METHOD ===")
    try:
        result = detector.analyze_content(test_url, method=method)
        print(f"Result: {result}")
        
        if result:
            is_phishing = result.get('isPhishing', False)  # Fixed key name
            confidence = result.get('confidence', 0)
            score = result.get('riskScore', 0)  # Fixed key name
            
            print(f"Is Phishing: {is_phishing}")
            print(f"Confidence: {confidence:.2f}")
            if score:
                print(f"Risk Score: {score:.2f}")
            
            if 'indicators' in result:
                print(f"Indicators: {result['indicators'][:3]}...")  # Show first 3 indicators
                
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

print(f"\nExpected: This URL should be detected as PHISHING because:")
print("- It contains 'login.SkyPe.com' (brand impersonation)")
print("- It has suspicious random hash patterns") 
print("- It mimics a legitimate login page structure")