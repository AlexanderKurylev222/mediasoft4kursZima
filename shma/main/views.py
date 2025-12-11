from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import LoginForm

def main_page(request):
    return render(request, 'main/gastromir.html')

def corzina(request):
    return render(request, 'main/corzina.html')

def dostavka(request):
    return render(request, 'main/dostavka.html')


def ocompanii(request):
    return render(request, 'main/ocompanii.html')

def vacansii(request):
    return render(request, 'main/vacansii.html')

def index(request):
    return render(request, 'main/index.html')


def profile(request):
    return render(request, 'main/profile.html')

def login(request):
    return render(request, 'main/login.html')

def submit_question(request):
    return render(request, 'main/submit_question.html')

def view_questions(request):
    return render(request, 'main/view_questions.html')

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegistrationForm

#регистрация
def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect('dashboard')  
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})

#логин
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'main/login.html', {'form': form})

from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    return render(request, 'main/profile.html', {'user': request.user})


from django.shortcuts import render, redirect
from .forms import UserQuestionForm
from .models import UserQuestion


def submit_question(request):
    if request.method == 'POST':
        form = UserQuestionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('view_questions')
    else:
        form = UserQuestionForm()
    
    return render(request, 'main/submit_question.html', {'form': form})

def view_questions(request):
    questions = UserQuestion.objects.all()
    return render(request, 'main/view_questions.html', {'questions': questions})

