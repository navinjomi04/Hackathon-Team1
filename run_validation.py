import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from backend.api.service import upload_document, ask_question, get_uploaded_documents, get_memory_timeline
    print("✓ Backend API Import: PASS")
except Exception as e:
    print(f"✗ Backend API Import: FAIL ({e})")
    sys.exit(1)

def run_validation():
    print("\n--- SYSTEM VALIDATION ---")
    
    # 1. Test Document Upload
    test_doc = "validation_test.txt"
    with open(test_doc, "w") as f:
        f.write("""
        UniAssist Verification Document
        Section: Hostel Timings
        The gate opens at 6:00 AM and closes at 10:30 PM.
        Late entry requires a permit.
        
        Section: Fees
        Tuition is $2000. Hostel fee is $500.
        """)
        
    try:
        print("Testing Upload...")
        info = upload_document(test_doc)
        if info and info['name'] == test_doc:
            print("✓ Document Upload: PASS")
        else:
            print("✗ Document Upload: FAIL")

        # 2. Test Retrieval & Answer (The Critical Bug)
        print("Testing Question: 'What are the hostel timings?'")
        ans = ask_question("What are the hostel timings?")
        print(f"Response: {ans}")
        if "10:30 PM" in ans:
            print("✓ Answer Content: PASS")
        else:
            print("✗ Answer Content: FAIL (Actual answer text missing)")

        # 3. Test Intent Separation
        print("Testing Question: 'How much is the hostel fee?'")
        ans_fee = ask_question("How much is the hostel fee?")
        if "$500" in ans_fee and "10:30 PM" not in ans_fee:
            print("✓ Intent Separation: PASS")
        else:
            print("✗ Intent Separation: FAIL")

        # 4. Test Memory Timeline
        print("Testing Memory Timeline...")
        timeline = get_memory_timeline()
        if len(timeline) >= 2:
            print("✓ Memory Timeline: PASS")
        else:
            print("✗ Memory Timeline: FAIL")

        print("\n--- VALIDATION SUMMARY ---")
        # In a real script we'd track counts, but for this audit we see the prints.
        
    finally:
        if os.path.exists(test_doc):
            os.remove(test_doc)

if __name__ == "__main__":
    run_validation()
