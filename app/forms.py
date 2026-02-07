from django import forms
from .models import *


class NotesForme(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ('title','content')