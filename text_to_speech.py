import pyttsx3 # library for converting text to speech
import pyttsx3

def speak(text, rate=150, voice_index=1):
    
    engine = pyttsx3.init()

    # Set speaking rate
    engine.setProperty('rate', rate)

    # Get available voices and set desired one
    voices = engine.getProperty('voices')
    if voice_index < len(voices):
        engine.setProperty('voice', voices[voice_index].id)
    else:
        print(f"⚠️ Voice index {voice_index} not found, using default voice.")

    # Speak the text
    engine.say(text)
    engine.runAndWait()
# Test the function when this file runs directly
if __name__ == "__main__":
    speak("Hello!")
