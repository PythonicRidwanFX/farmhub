from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import PoultryRecordForm
from .models import PoultryRecord


@login_required
def add_poultry_record(request):
    profile = request.user.farm_profile

    if request.method == 'POST':
        form = PoultryRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.profile = profile
            record.save()
            messages.success(request, 'Poultry record added successfully.')
            return redirect('poultry_list')
    else:
        form = PoultryRecordForm()

    return render(request, 'poultry/add_record.html', {'form': form})


@login_required
def poultry_record_list(request):
    profile = request.user.farm_profile
    records = PoultryRecord.objects.filter(profile=profile).order_by('-date', '-id')
    return render(request, 'poultry/record_list.html', {'records': records})