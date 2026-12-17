import json

def display_verse(key):
    """Simulates sending a verse to OBS via WebSocket."""
    try:
        with open("bible.json", "r") as f:
            bible = json.load(f)
    except FileNotFoundError:
        print("Error: bible.json not found")
        return
    
    verse_text = bible.get(key)
    
    if verse_text:
        print("\n" + "="*50)
        print(f"[MOCK OBS] Updating Text Source: ScriptureDisplay")
        print(f"[MOCK OBS] Reference: {key}")
        print(f"[MOCK OBS] Text: {verse_text}")
        print("="*50 + "\n")
        print("✓ Successfully sent to OBS (simulated)")
    else:
        print(f"✗ Verse {key} not found in local database")
        print("Operator should be notified to check reference")

if __name__ == "__main__":
    display_verse("John 3:16")