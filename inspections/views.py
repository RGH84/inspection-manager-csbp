from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Inspection
from .forms import InspectionForm


@login_required
def index(request):
    search = request.GET.get('search', '')
    
    # FLAW 3: Injection (A03:2021)
    # User input is concatenated directly into the SQL query.
    query = (
        "SELECT * FROM inspections_inspection "
        f"WHERE user_id = {request.user.id} "
        f"AND site_name LIKE '%{search}%'"
    )
    inspections = Inspection.objects.raw(query)
       
    #FIX: Use Django ORM to prevent SQL injection.
    #inspections = Inspection.objects.filter(
      #  user=request.user,
      #  site_name__icontains=search
    #)
    
    return render(request, 'inspections/index.html', {
        'inspections': inspections,
        'search': search
    })
    
@login_required
def add_inspection(request):
    if request.method == 'POST':
        form = InspectionForm(request.POST)

        if form.is_valid():
            inspection = form.save(commit=False)
            inspection.user = request.user

            # FLAW 2: Cryptographic Failures (A02:2021)
            # The access code is stored in plaintext.

            # FIX: Encrypt the access code before saving.
            # inspection.encrypt_access_code()

            inspection.save()

            return redirect('index')
    else:
        form = InspectionForm()

    return render(request, 'inspections/add.html', {
        'form': form
    })
    
@login_required
def inspection_detail(request, inspection_id):
    # FLAW 1: Broken Access Control (A01:2021)
    # The ownership of the inspection is not checked.
    inspection = get_object_or_404(
        Inspection,
        id=inspection_id
    )

    # FIX: Only allow users to access their own inspections.
    # inspection = get_object_or_404(
    #     Inspection,
    #     id=inspection_id,
    #     user=request.user
    # )

    return render(request, 'inspections/detail.html', {
        'inspection': inspection
    })
    
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })