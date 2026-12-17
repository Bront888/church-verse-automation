from parser import parse_reference
from mock_obs import display_verse

def main():
    print("Church Verse Automation - MVP (Formal Mode)")
    print("Type a scripture reference or 'quit' to exit")
    print("Example: John 3:16")
    print("-" * 50)
    
    while True:
        user_input = input("\nPastor says: ")
        
        if user_input.lower() == "quit":
            print("Shutting down...")
            break
        
        result = parse_reference(user_input)
        
        if result:
            print(f"Detected: {result['key']}")
            display_verse(result['key'])
        else:
            print("No formal scripture reference detected. System remains idle.")
            print("This is intentional. We do not guess.")

if __name__ == "__main__":
    main()