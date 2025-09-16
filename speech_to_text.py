import speech_recognition as sr  # importing library to convert speech to text

def speech_to_text():
    r = sr.Recognizer()  #creating a recognizer object
    r.pause_threshold = 1  # Allows 1 second of silence before considering speech finished.

    with sr.Microphone() as source:
        print("Adjusting for background noise..")
        r.adjust_for_ambient_noise(source, duration=2) #listens for a few seconds to measure background noise level.
        print(" Speak now")
        audio = r.listen(source, timeout=5, phrase_time_limit=10) #wait max 5 sec for you to start speaking.,phrase_time_limit=10 → record max 10 sec of audio.

    try:
        voice_data = r.recognize_google(audio, language="en-IN")  # use Indian English model
        return voice_data
    except sr.UnknownValueError:
        print("❌ Could not understand the audio")
        return None
    except sr.RequestError:
        print("⚠️ Could not connect to Google Speech API, check your internet")
        return None


# Run the function when this file is executed directly
if __name__ == "__main__":
    result = speech_to_text()
    if result:
        print("✅ You said:", result)
    else:
        print("⚠️ No speech detected. Try again.")
