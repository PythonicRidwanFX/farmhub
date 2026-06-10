from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import PiggeryRecordForm
from .models import PiggeryRecord


@login_required
def add_piggery_record(request):
    profile = request.user.farm_profile

    if request.method == 'POST':
        form = PiggeryRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.profile = profile
            record.save()
            messages.success(request, 'Piggery record added successfully.')
            return redirect('piggery_list')
    else:
        form = PiggeryRecordForm()

    return render(request, 'piggery/add_record.html', {'form': form})


@login_required
def piggery_record_list(request):
    profile = request.user.farm_profile
    records = PiggeryRecord.objects.filter(profile=profile).order_by('-date', '-id')
    return render(request, 'piggery/record_list.html', {'records': records})