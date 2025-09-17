import text_to_speech
import speech_to_text
import datetime
import webbrowser

def Action(data):
    user_data = data.lower()

    # Predefined responses
    if "what is your name" in user_data:
        text_to_speech.speak("my name is virtual assistant")
        return "my name is virtual assistant"

    elif "hello" in user_data or "hiii" in user_data:
        text_to_speech.speak("hey, how can i help you")
        return "hey, how can i help you"

    elif "good morning" in user_data:
        text_to_speech.speak("good morning")
        return "good morning"

    elif "time now" in user_data:
        current_time = datetime.datetime.now()
        Time = f"{current_time.hour} hour : {current_time.minute} minute"
        text_to_speech.speak(Time)
        return Time

    elif "shutdown" in user_data:
        text_to_speech.speak("okay")
        return "okay"

    # Predefined websites
    elif "youtube" in user_data:
        webbrowser.open("https://www.youtube.com/")
        text_to_speech.speak("YouTube is now ready for you")
        return "YouTube is now ready for you"

    elif "google" in user_data:
        webbrowser.open("https://www.google.com/")
        text_to_speech.speak("Google is now ready for you")
        return "Google is now ready for you"

    elif "chatgpt" in user_data:
        webbrowser.open("https://chatgpt.com/")
        text_to_speech.speak("ChatGPT is now ready for you")
        return "ChatGPT is now ready for you"

    # Generic open command
    elif "open " in user_data:
        # Extract website name after "open "
        website = user_data.split("open ")[1].strip()
        if website:
            url = f"https://www.{website}.com"
            webbrowser.open(url)
            text_to_speech.speak(f"{website} is now ready for you")
            return f"{website} is now ready for you"
        else:
            text_to_speech.speak("Please specify a website to open")
            return "Please specify a website to open"

    # Fallback for unrecognized commands
    else:
        text_to_speech.speak("not able to understand")
        return "not able to understand"
