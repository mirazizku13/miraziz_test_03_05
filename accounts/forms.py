from django import forms
from accounts.models import User
from django.contrib.auth import authenticate

class RegisterForm(forms.ModelForm):
    re_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'first_name','last_name', 'password', 're_password')
        widgets = {
            'password': forms.PasswordInput(),
        }


    def clean(self):
        password = self.cleaned_data.get('password')
        re_password = self.cleaned_data.get('re_password')
        if password != re_password:
            raise forms.ValidationError("Passwords don't match")
        self.cleaned_data.pop('re_password')
        return self.cleaned_data

    def save(self, commit=True):
        password = self.cleaned_data.pop('password')
        user = User(**self.cleaned_data)
        user.set_password(password)
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        user = authenticate(username=username, password=password)

        if not user:
            raise forms.ValidationError("User not found")

        cleaned_data['user'] = user
        return cleaned_data

class User_profileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username','email')