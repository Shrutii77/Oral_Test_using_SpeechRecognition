import pyttsx3
import speech_recognition as sr


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
def recognize_speech():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        speak("Please speak your answer.")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        answer = recognizer.recognize_google(audio)
        return answer
    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand your answer.")
        return None
def main():
    speak("Welcome to the Exam Management System.")

    print("What is your name")

    speak("Thank you for participating in the exam.")
print("hipp")
if __name__ == "__main__":
    main()