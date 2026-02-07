from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout_user'),
    path('quizzes/', views.quiz_list, name='quiz_list'),

    path('start_quiz/<int:quiz_id>/', views.start_quiz, name='start_quiz'),
    path('submit_quiz/<int:quiz_id>/', views.submit_quiz, name='submit_quiz'),
    path('my-results/', views.my_results, name='my_results'),
    path('about/', views.about, name='about'),


    # API route
    # path("fetch-api/<int:quiz_id>/", views.fetch_quiz_api, name="fetch_api"),
]
