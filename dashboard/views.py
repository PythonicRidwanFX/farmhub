from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from catfish.models import CatfishRecord
from poultry.models import PoultryRecord
from piggery.models import PiggeryRecord

from .forms import BeginnerPlannerForm
from .services import (
    catfish_beginner_plan,
    poultry_layer_beginner_plan,
    poultry_broiler_beginner_plan,
    piggery_beginner_plan,
)


@login_required
def dashboard_view(request):
    profile = request.user.farm_profile
    selected_farm_types = profile.farm_types.all()
    selected_slugs = [farm_type.slug for farm_type in selected_farm_types]

    form = BeginnerPlannerForm(request.GET or None)

    catfish_plan = None
    poultry_plan = None
    piggery_plan = None

    catfish_records_count = CatfishRecord.objects.filter(profile=profile).count()
    poultry_records_count = PoultryRecord.objects.filter(profile=profile).count()
    piggery_records_count = PiggeryRecord.objects.filter(profile=profile).count()

    if profile.experience_level == 'beginner':
        if form.is_valid():
            catfish_count = form.cleaned_data.get('catfish_count') or 0
            poultry_count = form.cleaned_data.get('poultry_count') or 0
            poultry_type = form.cleaned_data.get('poultry_type') or 'layers'
            piggery_male_count = form.cleaned_data.get('piggery_male_count') or 0
            piggery_female_count = form.cleaned_data.get('piggery_female_count') or 0
        else:
            catfish_count = 200
            poultry_count = 100
            poultry_type = 'layers'
            piggery_male_count = 1
            piggery_female_count = 5

        if 'catfish' in selected_slugs:
            catfish_plan = catfish_beginner_plan(catfish_count)

        if 'poultry' in selected_slugs:
            if poultry_type == 'layers':
                poultry_plan = poultry_layer_beginner_plan(poultry_count)
            else:
                poultry_plan = poultry_broiler_beginner_plan(poultry_count)

        if 'piggery' in selected_slugs:
            piggery_plan = piggery_beginner_plan(
                piggery_male_count,
                piggery_female_count
            )

    context = {
        'profile': profile,
        'selected_farm_types': selected_farm_types,
        'selected_slugs': selected_slugs,
        'is_beginner': profile.experience_level == 'beginner',
        'is_catfish': 'catfish' in selected_slugs,
        'is_poultry': 'poultry' in selected_slugs,
        'is_piggery': 'piggery' in selected_slugs,
        'planner_form': form,
        'catfish_plan': catfish_plan,
        'poultry_plan': poultry_plan,
        'piggery_plan': piggery_plan,
        'catfish_records_count': catfish_records_count,
        'poultry_records_count': poultry_records_count,
        'piggery_records_count': piggery_records_count,
    }

    return render(request, 'dashboard/dashboard.html', context)