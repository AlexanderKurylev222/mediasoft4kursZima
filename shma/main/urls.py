from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('main/', views.main_page, name='main_page'),  # Главная страница main
    path('corzina/', views.corzina, name='corzina'),  # Корзина
    path('dostavka/', views.dostavka, name='dostavka'),  # Доставка
    path('ocompanii/', views.ocompanii, name='ocompanii'),  # О компании
    path('vacansii/', views.vacansii, name='vacansii'),  # Вакансии
    path('', views.index, name='index'),  # Главная страница
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),  # Добавлен маршрут logout
    path('submit/', views.submit_question, name='submit_question'),
    path('view/', views.view_questions, name='view_questions'),
]
