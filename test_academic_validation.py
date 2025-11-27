"""
Test script to verify academic question validation
"""
import requests
import json

# Test cases
test_questions = [
    # Academic questions (should be accepted)
    ("What is photosynthesis?", True),
    ("Explain Newton's laws of motion", True),
    ("What is the Pythagorean theorem?", True),
    ("Describe the water cycle", True),
    ("What are the causes of World War 2?", True),
    
    # Non-academic questions (should be rejected)
    ("What is the weather today?", False),
    ("What time is it?", False),
    ("Tell me a joke", False),
    ("What's the latest news?", False),
    ("Where can I buy a laptop?", False),
]

def test_question(question, should_accept):
    """Test a single question"""
    url = "http://localhost:5000/ask"
    payload = {"question": question, "stream": False}
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer", "")
            
            # Check if it was rejected
            is_rejected = "academic and educational questions only" in answer.lower()
            
            if should_accept and not is_rejected:
                print(f"✓ PASS: '{question}' - Accepted (as expected)")
                return True
            elif not should_accept and is_rejected:
                print(f"✓ PASS: '{question}' - Rejected (as expected)")
                return True
            else:
                print(f"✗ FAIL: '{question}' - Expected {'accept' if should_accept else 'reject'}, got {'reject' if is_rejected else 'accept'}")
                print(f"  Response: {answer[:100]}...")
                return False
        else:
            print(f"✗ ERROR: '{question}' - HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ ERROR: '{question}' - {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 70)
    print("Testing Academic Question Validation")
    print("=" * 70)
    print("\nMake sure the Flask app is running on http://localhost:5000\n")
    
    passed = 0
    failed = 0
    
    for question, should_accept in test_questions:
        if test_question(question, should_accept):
            passed += 1
        else:
            failed += 1
        print()
    
    print("=" * 70)
    print(f"Results: {passed} passed, {failed} failed out of {len(test_questions)} tests")
    print("=" * 70)
