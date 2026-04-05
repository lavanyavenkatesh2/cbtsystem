import sys
import os

# Add backend to path to import modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.handlers.bio_handlers import BioNameHandler
from app.core.cbt_logic import CBTState

def test_extraction():
    handler = BioNameHandler()
    
    test_cases = [
        # English
        ("Rama", "en", "Rama"),
        ("My name is Rama", "en", "Rama"),
        ("I'm Rama", "en", "Rama"),
        ("Call me Rama", "en", "Rama"),
        ("my name is rama.", "en", "rama"), # Case and punctuation
        
        # Tamil
        ("ரமா", "ta", "ரமா"),
        ("என் பெயர் ரமா", "ta", "ரமா"),
        ("நான் ரமா", "ta", "ரமா"),
    ]
    
    print(f"{'Input':<25} | {'Lang':<5} | {'Expected':<10} | {'Result':<10} | {'Status'}")
    print("-" * 70)
    
    all_passed = True
    for user_input, lang, expected in test_cases:
        # Mock session_data
        session_data = {}
        analysis = {}
        
        handler.handle(user_input, session_data, analysis, lang)
        result = session_data.get("patient_name")
        
        status = "✅ PASS" if result == expected else f"❌ FAIL (Got: {result})"
        if result != expected:
            all_passed = False
            
        print(f"{user_input:<25} | {lang:<5} | {expected:<10} | {result:<10} | {status}")

    if all_passed:
        print("\n🎉 All name extraction tests passed!")
    else:
        print("\n⚠️ Some tests failed.")

if __name__ == "__main__":
    test_extraction()
