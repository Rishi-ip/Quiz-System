from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Quiz, Question
from django.contrib.auth import authenticate, login, logout
from .models import Quiz, Question, Option, Attempt, Answer, Student
from django.contrib.auth.decorators import login_required


def home(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/home.html', {'quizzes': quizzes})


def register_user(request):
    if request.method == 'POST':
        fullname = request.POST['fullname']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        Student.objects.create(user=user, email=email, full_name=fullname)
        messages.success(request, "Account created successfully! You can now login.")
        return redirect('login')

    return render(request, 'quiz/register.html')


def login_user(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            username = User.objects.get(email=email).username
        except User.DoesNotExist:
            messages.error(request, "Invalid Email or Password")
            return redirect('login')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'quiz/login.html')


def logout_user(request):
    logout(request)
    messages.info(request, "Logged out successfully")
    return redirect('login')


@login_required
def quiz_list(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        student = None

    quizzes = Quiz.objects.all()
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes, 'student': student})


@login_required
def start_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()  
    return render(request, 'quiz/start_quiz.html', {'quiz': quiz, 'questions': questions})


# ✅ Submit Quiz Page
# @login_required
# def submit_quiz(request, quiz_id):
#     quiz = get_object_or_404(Quiz, id=quiz_id)
#     questions = quiz.questions.all()

#     correct = 0
#     total = questions.count()

#     for question in questions:
#         selected_option_id = request.POST.get(f'question_{question.id}')
#         if selected_option_id:
#             selected_option = Option.objects.get(id=selected_option_id)
#             if selected_option.is_correct:
#                 correct += 1

#     score = round((correct / total) * 100, 2) if total > 0 else 0

#     student = Student.objects.get(user=request.user)

#     # ✅ Delete duplicates and keep only one latest attempt
#     Attempt.objects.filter(student=student, quiz=quiz).delete()

#     # ✅ Now safely create a new attempt
#     Attempt.objects.create(student=student, quiz=quiz, score=score, completed=True)

#     return render(request, 'quiz/result.html', {
#         'quiz': quiz,
#         'score': score,
#         'correct': correct,
#         'total': total,
#     })

@login_required
def submit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()

    student = Student.objects.get(user=request.user)

    Attempt.objects.filter(student=student, quiz=quiz).delete()

    correct = 0
    total = questions.count()

    attempt = Attempt.objects.create(student=student, quiz=quiz, completed=True)

    results = []  

    for question in questions:
        selected_option_id = request.POST.get(f'question_{question.id}')
        selected_option = None
        is_correct = False

        if selected_option_id:
            selected_option = Option.objects.get(id=selected_option_id)
            # Save individual answer
            Answer.objects.create(
                attempt=attempt,
                question=question,
                selected_option=selected_option
            )
            if selected_option.is_correct:
                correct += 1
                is_correct = True

        correct_option = question.options.filter(is_correct=True).first()

        results.append({
            'question': question,
            'selected_option': selected_option,
            'correct_option': correct_option,
            'is_correct': is_correct,
        })

    score = round((correct / total) * 100, 2) if total > 0 else 0

    attempt.score = score
    attempt.save()

    return render(request, 'quiz/result.html', {
        'quiz': quiz,
        'score': score,
        'correct': correct,
        'total': total,
        'results': results,   
    })



@login_required
def my_results(request):
    student = Student.objects.get(user=request.user)
    attempts = Attempt.objects.filter(student=student).order_by('-date_attempted')
    return render(request, 'quiz/my_result.html', {'attempts': attempts})



# @csrf_exempt
# def add_questions_api(request):
#     if request.method != "POST":
#         return JsonResponse({'error': 'POST method required'}, status=400)

#     data = json.loads(request.body.decode('utf-8'))

#     quiz_id = data.get("quiz_id")
#     questions = data.get("questions", [])

#     try:
#         quiz = Quiz.objects.get(id=quiz_id)
#     except Quiz.DoesNotExist:
#         return JsonResponse({'error': 'Quiz does not exist'}, status=404)

#     added_count = 0

#     for q in questions:
#         Question.objects.create(
#             quiz=quiz,
#             question=q["text"],
#             option1=q["option1"],
#             option2=q["option2"],
#             option3=q["option3"],
#             option4=q["option4"],
#             correct_answer=q["correct"]
#         )
#         added_count += 1

#     return JsonResponse({"status": "success", "added_questions": added_count})




def about(request):
    return render(request, 'quiz/aboutus.html')



