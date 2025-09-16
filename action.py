import text_to_speech
import speech_to_text
import datetime
import webbrowser


def Action(data):
    user_data=data.lower()
    if"what is your name"in user_data:
     text_to_speech.speak("my name is virtual assistant")
     return "my name is virtual assistant"
    elif "hello"in user_data or "hiii" in user_data:
     text_to_speech.speak("hey,how can i help you ")
     return "hey,how can i help you"

    elif"good morning"in user_data:
     text_to_speech.speak("good morning")
     return "good morning"
    elif"time now"in user_data:
     current_time=datetime.now()
     Time=(str)(current_time)+"hour:" ,(str)(current_time.minute )+"Minute"
     text_to_speech.speak(Time)
     return Time
    elif"shutdown"in user_data:
     text_to_speech.speak("okay")
     return "okay"

    elif"youtube"in user_data:
     webbrowser.open("https://www.youtube.com/")
     text_to_speech.speak("youtube is now ready for you")
     return "youtube is now ready for you"

    elif"google"in user_data:
     webbrowser.open("https://www.google.com/")
     text_to_speech.speak("Google is now ready for you")
     return "Google is now ready for you"

    elif"chatgpt"in user_data:
     webbrowser.open("https://chatgpt.com/")
     text_to_speech.speak("Chatgpt is now ready for you")
     return "chatgpt is now ready for you"


    else:
     text_to_speech.speak("not able to understand")
     return "not able to understand"