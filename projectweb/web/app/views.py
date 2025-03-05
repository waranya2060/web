from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *

# A. Show all courses
def show_courses(request):
    courses = Course.objects.all()
    return render(request, 'courseapp/show_courses.html', {'courses': courses})

# B. Search courses by code
def search_by_code(request):
    if request.method == "POST":
        code = request.POST['code']
        courses = Course.objects.filter(code=code)
        return render(request, 'courseapp/show_courses.html', {'courses': courses})
    return render(request, 'courseapp/search_by_code.html')

# C. Search courses by name
def search_by_name(request):
    if request.method == "POST":
        name = request.POST['name']
        courses = Course.objects.filter(name__icontains=name)
        return render(request, 'courseapp/show_courses.html', {'courses': courses})
    return render(request, 'courseapp/search_by_name.html')

# D. Edit course by code
def edit_course(request, code):
    course = get_object_or_404(Course, code=code)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('show_courses')
    else:
        form = CourseForm(instance=course)
    return render(request, 'courseapp/edit_course.html', {'form': form})

# E. Delete course by code
def delete_course(request, code):
    course = get_object_or_404(Course, code=code)
    if request.method == "POST":
        course.delete()
        return redirect('show_courses')
    return render(request, 'courseapp/delete_course.html', {'course': course})
