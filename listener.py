import json
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from parser import parse_reference
from mock_obs import display_verse

# Queue to pass audio from microphone to recognizer
audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    """Called by sounddevice for each audio block."""
    if status:
        print(f"Audio status: {status}")
    audio_queue.put(bytes(indata))

def main():
    print("Church Verse Automation - Speech Mode")
    print("Speak a scripture reference. Example: John chapter three verse sixteen")
    print("Press Ctrl + C to stop")
    print("-" * 50)

    # Load the offline model
    model = Model("model")
    recognizer = KaldiRecognizer(model, 16000)

    # Start microphone stream: 16kHz, mono
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype="int16",
                           channels=1, callback=audio_callback):
        print("Listening... Speak now.")
        while True:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                
                if text:
                    print(f"\nHeard: {text}")
                    parsed = parse_reference(text)
                    
                    if parsed:
                        print(f"Detected: {parsed['key']}")
                        display_verse(parsed['key'])
                    else:
                        print("No formal scripture reference detected. System remains idle.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nShutting down listener...")
    except Exception as e:
        print(f"Error: {e}")
        print("Please ensure your microphone is connected and permitted.")