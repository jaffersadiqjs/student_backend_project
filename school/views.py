from django.shortcuts import render, redirect
from .models import Student, Teacher, Course, Exam, Attendance, Marks, Parent
from .forms import MarksForm, AttendanceForm
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')

@login_required
def students(request):
    data = Student.objects.all()
    return render(request, 'students.html', {'students': data})

@login_required
def teachers(request):
    data = Teacher.objects.all()
    return render(request, 'teachers.html', {'teachers': data})

@login_required
def courses(request):
    data = Course.objects.all()
    return render(request, 'courses.html', {'courses': data})

@login_required
def exams(request):
    data = Exam.objects.all()
    return render(request, 'exams.html', {'exams': data})

@login_required
def attendance(request):
    if request.method == "POST":
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance')
    else:
        form = AttendanceForm()
    data = Attendance.objects.all()
    return render(request, 'attendance.html', {'form': form, 'attendance': data})

@login_required
def marks(request):
    if request.method == "POST":
        form = MarksForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('marks')
    else:
        form = MarksForm()
    data = Marks.objects.all()
    return render(request, 'marks.html', {'form': form, 'marks': data})

@login_required
def parent_dashboard(request):
    student = Parent.objects.get(user=request.user).student
    marks = Marks.objects.filter(student=student)
    attendance = Attendance.objects.filter(student=student)
    return render(request, 'parent_dashboard.html', {'student': student, 'marks': marks, 'attendance': attendance})
