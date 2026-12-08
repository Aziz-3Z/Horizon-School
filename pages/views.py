from django.shortcuts import render, redirect, get_object_or_404
from .models import Grade
from .forms import GradeForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required

def home(request):
    page_title = "Horizon School"
    user_name = "Aziz"

    return render(request, "pages/home.html", {
        "page_title": page_title,
        "user_name": user_name
    })

def login(request):
    return render(request, "pages/login.html", {
        "page_title": "Horizon School",
        "user_name": "Aziz"
    })
def contact(request):
    return render(request, "pages/contact.html", {
        "page_title": "Horizon School",
        "user_name": "Aziz"
    })
@login_required
def grade_list(request):
    grades = Grade.objects.filter(user=request.user)

    return render(request, "pages/grade_list.html", {
        "grades": grades,
        "page_title": "Horizon School",
        "user_name": request.user.username,
    })
@login_required
def grade_create(request):
    if request.method == "POST":
        grade_form = GradeForm(request.POST)
        if grade_form.is_valid():
            grade = grade_form.save(commit=False)
            grade.user = request.user
            grade.save()
            return redirect("grade_list")
    else:
        grade_form = GradeForm()

    return render(request, "pages/grade_form.html", {
        "grade_form": grade_form,
        "page_title": "Horizon School",
        "user_name": request.user.username,
    })
@login_required
def grade_detail(request, id):
    grade = get_object_or_404(
        Grade, id=id, user=request.user
    )

    return render(request, "pages/grade_detail.html", {
        "grade": grade,
        "page_title": "Horizon School",
        "user_name": request.user.username,
    })
@login_required
def grade_update(request, id):
    grade = get_object_or_404(Grade, id=id, user=request.user)

    if request.method == "POST":
        grade_form = GradeForm(request.POST, instance=grade)
        if grade_form.is_valid():
            grade_form.save()
            return redirect("grade_detail", id=grade.id)
    else:
        grade_form = GradeForm(instance=grade)

    return render(request, "pages/grade_form.html", {
        "grade_form": grade_form,
        "page_title": "Horizon School",
       "user_name": request.user.username
    })
@login_required
def grade_delete(request, id):
    grade = get_object_or_404(Grade, id=id, user=request.user)

    if request.method == "POST":
        grade.delete()
        return redirect("grade_list")

    return render(request, "pages/grade_confirm_delete.html", {
        "grade": grade,
        "page_title": "Horizon School",
        "user_name": request.user.username
    })
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("grade_list")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {
        "form": form,
    })
@login_required
def dashboard(request):
    grades = Grade.objects.filter(user=request.user)

    total = 0
    count = 0

    for grade in grades:
        total += grade.score
        count += 1

    average = 0

    if count == 0:
        message = "No grades yet."
        color = "warning"
    else:
        average = total / count

        if average >= 90:
            message = "Excellent work!"
            color = "success"
        elif average >= 60:
            message = "Keep improving!"
            color = "warning"
        else:
            message = "You need more practice."
            color = "danger"

    return render(request, "pages/dashboard.html", {
        "smart_value": round(average, 1),
        "message": message,
        "message_color": color,
        "records": grades,
        "page_title": "Horizon School",
        "user_name": request.user.username,
    })