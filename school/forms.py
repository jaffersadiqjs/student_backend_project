from django import forms
from .models import Marks, Attendance

class MarksForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['student', 'exam', 'marks']

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'date', 'status']
