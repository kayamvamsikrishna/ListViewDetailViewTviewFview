from django import forms
from app1.models import *

class CollegeForm(forms.ModelForm):
    class Meta:
        model=College
        fields='__all__'

#I'M CREATING THE FORM FOR TVIEW-FVIEW BUT NOT FOR DETAILVIEW AND LIST VIEW
