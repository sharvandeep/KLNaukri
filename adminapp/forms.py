from django import forms
from .models import useraccount

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = useraccount
        fields = ['firstname', 'lastname', 'email', 'phonenumber', 'role', 'password']