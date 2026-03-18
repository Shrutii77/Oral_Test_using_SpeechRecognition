from django.shortcuts import render
from .models import Question, Answer
from .forms import SpeechAnswerForm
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


def conduct_exam(request, question_id):
    question = Question.objects.get(pk=question_id)
    correct_answer = Answer.objects.get(question=question, is_correct=True)
    time_limit = 10

    if request.method == 'POST':
        form = SpeechAnswerForm(request.POST)
        if form.is_valid():
            user_answer = form.cleaned_data['answer']
            # Compare user_answer with correct_answer.text and handle accordingly
            # You may want to modify the recognize_speech function to store the user's answer in the database.
    else:
        form = SpeechAnswerForm()

    return render(request, 'conduct_viva.html', {'question': question, 'form': form})

def index(request):
    questions = Question.objects.all()
    return render(request, 'index.html', {'questions': questions})