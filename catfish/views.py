from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import CatfishRecordForm
from .models import CatfishRecord


@login_required
def add_catfish_record(request):
    profile = request.user.farm_profile

    if request.method == 'POST':
        form = CatfishRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.profile = profile
            record.save()
            messages.success(request, 'Catfish record added successfully.')
            return redirect('catfish_list')
    else:
        form = CatfishRecordForm()

    return render(request, 'catfish/add_record.html', {'form': form})


@login_required
def catfish_record_list(request):
    profile = request.user.farm_profile
    records = CatfishRecord.objects.filter(profile=profile).order_by('-date', '-id')
    return render(request, 'catfish/record_list.html', {'records': records})