import speech_recognition as sr
import pyttsx3
import time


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


def conduct_exam(question, correct_answer, time_limit):
    speak("Question: " + question)
    speak("You have " + str(time_limit) + " seconds to answer.")

    start_time = time.time()
    user_answer = recognize_speech()
    end_time = time.time()

    if user_answer is not None:
        if user_answer.lower() == correct_answer.lower():
            speak("Correct! You answered in " + str(round(end_time - start_time, 2)) + " seconds.")
        else:
            speak("Incorrect. The correct answer is: " + correct_answer)
    else:
        speak("Time's up! The correct answer is: " + correct_answer)


def main():
    speak("Welcome to the Exam Management System.")

    # Example question, answer, and time limit
    question = "What is the capital of France?"
    correct_answer = "Paris"
    time_limit = 10  # in seconds

    # Conduct the exam
    conduct_exam(question, correct_answer, time_limit)

    speak("Thank you for participating in the exam.")


if __name__ == "__main__":
    main()