from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import get_user_model
from .models import UserQuestion
User = get_user_model()

class RegistrationForm(UserCreationForm):
    username = forms.CharField(label="Имя пользователя", max_length=150, required=True)
    email = forms.EmailField(label="Электронная почта", required=True)
    password1 = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput,
    )
    password2 = forms.CharField(
        label="Подтверждение пароля",
        widget=forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    phone_number = forms.CharField(required=False, label="Номер телефона")

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Имя пользователя",
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )

class UserQuestionForm(forms.ModelForm):
    class Meta:
        model = UserQuestion
        fields = ['full_name', 'phone_number', 'question', 'file']
        widgets = {
            'question': forms.Textarea(attrs={'rows': 4}),
        }
