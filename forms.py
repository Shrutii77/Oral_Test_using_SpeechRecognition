from django import forms


class SpeechAnswerForm(forms.Form):
    answer = forms.CharField(widget=forms.Textarea)
