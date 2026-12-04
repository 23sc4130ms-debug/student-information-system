from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.db.models import CharField, Q, Value
from django.db.models.functions import Cast, Concat
from django.utils.http import urlencode
from .models import Student
from .forms import StudentForm
from django.shortcuts import get_object_or_404
# Create your views here.

# def home(request):
#     return HttpResponse("Welcome to the Student Information System!")

# def about(request):
#     return HttpResponse("This is the About page of the Student Information System.")

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')  # Redirect to the student list page after successful creation
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {'form': form, 'title': 'Create Student'})

def student_list(request):
    search_query = request.GET.get('q', '').strip()

    students = Student.objects.all().order_by('last_name', 'first_name', 'id')
    if search_query:
        students = students.annotate(
            searchable_name=Concat(
                'first_name', Value(' '), 'middle_name', Value(' '), 'last_name',
                output_field=CharField(),
            ),
            searchable_year_level=Cast('year_level', output_field=CharField()),
        ).filter(
            Q(searchable_name__icontains=search_query)
            | Q(student_id__icontains=search_query)
            | Q(course__icontains=search_query)
            | Q(searchable_year_level__icontains=search_query)
        )

    paginator = Paginator(students, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    query_params = request.GET.copy()
    query_params.pop('page', None)

    return render(
        request, 
        'students/student_list.html',
        {
            'students': page_obj.object_list,
            'page_obj': page_obj,
            'search_query': search_query,
            'query_params': urlencode(query_params),
        }
        )

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')  # Redirect to the student list page after successful update
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {'form': form, 'title': 'Update Student'})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')  # Redirect to the student list page after successful deletion

    return render(request, 'students/student_confirm_delete.html', {'student': student})
