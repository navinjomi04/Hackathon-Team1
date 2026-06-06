import sys
import os
import re

# Ensure project root is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.api.service import upload_document, ask_question, get_uploaded_documents
from backend.rag.vector_store import _VECTOR_STORE, search_chunks
from backend.llm.groq_client import generate_answer

def run_trace(question):
    print(f"\n--- TRACING QUESTION: '{question}' ---")
    
    # 1. Document State
    docs = get_uploaded_documents()
    print(f"[STAGE 1] Uploaded Documents: {len(docs)}")
    if not docs:
        print("ERROR: No documents uploaded. Testing requires a document.")
        return

    # 2. Retrieval Step
    print(f"[STAGE 2] Retrieval...")
    context_chunks = search_chunks(question)
    print(f"Retrieved Chunks: {len(context_chunks)}")
    for i, chunk in enumerate(context_chunks):
        print(f"  Chunk {i+1} (first 100 chars): {chunk[:100].strip()}...")

    # 3. Context Assembly
    context = "\n\n".join(context_chunks)
    print(f"[STAGE 3] Context assembled ({len(context)} chars)")

    # 4. Answer Generation
    print(f"[STAGE 4] Answer Generation Logic...")
    answer = generate_answer(question, context)
    print(f"RAW ANSWER FROM LLM LOGIC:\n{answer}")
    
    print("-" * 40)

def test_full_repair():
    # Setup test document
    test_file = "audit_test.txt"
    content = """
    University Hostel Rules and Regulations:
    1. Timings: The hostel gate closes at 10:30 PM sharp every night. No student is allowed to enter or leave after this time without prior permission from the Warden.
    2. Attendance: Nightly attendance is marked at 9:00 PM in the mess hall.
    3. Fees: The hostel maintenance fee is $500 per semester, payable at the start of the term.
    """
    with open(test_file, "w") as f:
        f.write(content)
        
    try:
        print("Uploading audit test document...")
        upload_document(test_file)
        
        run_trace("What are the hostel timings?")
        run_trace("How much is the hostel fee?")
        run_trace("Is there attendance?")
        run_trace("What is the exam schedule?") # Should fail gracefully
        
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == "__main__":
    test_full_repair()
