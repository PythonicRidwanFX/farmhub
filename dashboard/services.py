import math


def catfish_beginner_plan(fish_count: int):
    if not fish_count or fish_count <= 0:
        return None

    density_per_m2 = 10
    pond_area_m2 = math.ceil(fish_count / density_per_m2)
    land_area_m2 = math.ceil(pond_area_m2 * 1.5)

    expected_survivors = math.floor(fish_count * 0.90)
    target_weight_kg_each = 1.0
    expected_total_harvest_kg = round(expected_survivors * target_weight_kg_each, 2)

    suggested_sizes = [
        (5, math.ceil(pond_area_m2 / 5)),
        (4, math.ceil(pond_area_m2 / 4)),
        (3, math.ceil(pond_area_m2 / 3)),
    ]

    stage_data = [
        ("Week 1-2", 2, 5, 8.0),
        ("Week 3-4", 2, 15, 6.0),
        ("Week 5-8", 4, 40, 5.0),
        ("Week 9-12", 4, 120, 4.0),
        ("Week 13-16", 4, 250, 3.0),
        ("Week 17-20", 4, 500, 2.5),
        ("Week 21-24", 4, 800, 2.0),
    ]

    feed_schedule = []
    total_feed_kg = 0

    for stage, weeks, avg_weight_g, rate_percent in stage_data:
        biomass_kg = (fish_count * avg_weight_g) / 1000
        daily_feed_kg = round(biomass_kg * (rate_percent / 100), 2)
        weekly_feed_kg = round(daily_feed_kg * 7, 2)
        stage_total_feed_kg = round(weekly_feed_kg * weeks, 2)
        total_feed_kg += stage_total_feed_kg

        feed_schedule.append({
            "stage": stage,
            "weeks": weeks,
            "avg_weight_g": avg_weight_g,
            "feeding_rate_percent": rate_percent,
            "daily_feed_kg": daily_feed_kg,
            "weekly_feed_kg": weekly_feed_kg,
            "stage_total_feed_kg": stage_total_feed_kg,
        })

    total_feed_kg = round(total_feed_kg, 2)

    return {
        "title": f"Catfish startup plan for {fish_count} fingerlings",
        "fish_count": fish_count,
        "pond_area_m2": pond_area_m2,
        "land_area_m2": land_area_m2,
        "suggested_sizes": suggested_sizes,
        "expected_survivors": expected_survivors,
        "target_weight_kg_each": target_weight_kg_each,
        "expected_total_harvest_kg": expected_total_harvest_kg,
        "estimated_total_feed_kg": total_feed_kg,
        "cycle": "About 24 weeks (around 5-6 months)",
        "feed_schedule": feed_schedule,
        "health_schedule": [
            "Before stocking: disinfect pond/tank, prepare clean water source, confirm fingerlings are healthy.",
            "Week 1-2: observe fish closely for stress, weak movement, poor feeding, or sudden mortality.",
            "Week 3-8: remove dead fish quickly, reduce feed waste, monitor water every day.",
            "Month 3-4: watch for disease signs, low oxygen stress, or unusual body wounds.",
            "Month 5-6: reduce handling stress and prepare fish for safe harvest."
        ],
        "care_points": [
            "Use healthy fingerlings from a trusted hatchery.",
            "Feed 2-3 times daily.",
            "Do not overfeed because leftover feed will damage water quality.",
            "Watch water color, odor, and fish movement every day.",
            "If fish gather at the surface gasping, treat it as urgent water-quality stress."
        ],
        "weekly_actions": [
            "Week 1-2: acclimatize and start feeding carefully.",
            "Week 3-4: monitor appetite and early growth.",
            "Month 2: sample fish size and adjust feed size.",
            "Month 3-4: strengthen water checks and growth monitoring.",
            "Month 5-6: sort market fish and prepare sales."
        ],
    }


def poultry_layer_beginner_plan(bird_count: int):
    if not bird_count or bird_count <= 0:
        return None

    floor_space_sqft = math.ceil(bird_count * 1.0)
    floor_space_with_buffer_sqft = math.ceil(floor_space_sqft * 1.15)
    floor_space_m2 = round(floor_space_with_buffer_sqft * 0.092903, 2)

    growth_feed_schedule = [
        ("Week 1-6", 6, 0.03),
        ("Week 7-12", 6, 0.055),
        ("Week 13-18", 6, 0.075),
        ("Week 19-30", 12, 0.105),
        ("Week 31-50", 20, 0.112),
        ("Week 51-72", 22, 0.115),
    ]

    feed_schedule = []
    total_feed_kg = 0

    for stage, weeks, daily_feed_per_bird_kg in growth_feed_schedule:
        total_daily_feed_kg = round(bird_count * daily_feed_per_bird_kg, 2)
        total_weekly_feed_kg = round(total_daily_feed_kg * 7, 2)
        stage_total_feed_kg = round(total_weekly_feed_kg * weeks, 2)
        total_feed_kg += stage_total_feed_kg

        feed_schedule.append({
            "stage": stage,
            "weeks": weeks,
            "daily_feed_per_bird_kg": daily_feed_per_bird_kg,
            "total_daily_feed_kg": total_daily_feed_kg,
            "total_weekly_feed_kg": total_weekly_feed_kg,
            "stage_total_feed_kg": stage_total_feed_kg,
        })

    total_feed_kg = round(total_feed_kg, 2)

    laying_start_weeks = "18-22 weeks"
    fifty_percent_production_weeks = "20-21 weeks"
    peak_production_weeks = "25-30 weeks"

    peak_lay_rate = 0.90
    normal_lay_rate = 0.80

    eggs_per_day_peak = math.floor(bird_count * peak_lay_rate)
    eggs_per_week_peak = eggs_per_day_peak * 7
    eggs_per_month_peak = eggs_per_day_peak * 30

    eggs_per_day_normal = math.floor(bird_count * normal_lay_rate)
    eggs_per_week_normal = eggs_per_day_normal * 7
    eggs_per_month_normal = eggs_per_day_normal * 30

    eggs_per_year_total = math.floor(bird_count * 320)

    return {
        "title": f"Layer poultry plan for {bird_count} birds",
        "bird_count": bird_count,
        "floor_space_sqft": floor_space_sqft,
        "floor_space_with_buffer_sqft": floor_space_with_buffer_sqft,
        "floor_space_m2": floor_space_m2,
        "estimated_total_feed_kg": total_feed_kg,
        "laying_start_weeks": laying_start_weeks,
        "fifty_percent_weeks": fifty_percent_production_weeks,
        "peak_production_weeks": peak_production_weeks,
        "eggs_per_day_peak": eggs_per_day_peak,
        "eggs_per_week_peak": eggs_per_week_peak,
        "eggs_per_month_peak": eggs_per_month_peak,
        "eggs_per_day_normal": eggs_per_day_normal,
        "eggs_per_week_normal": eggs_per_week_normal,
        "eggs_per_month_normal": eggs_per_month_normal,
        "eggs_per_year_total": eggs_per_year_total,
        "productive_sale_window": "Many flocks are evaluated for culling or sale after about 72 weeks, though some are kept longer depending on performance.",
        "feed_schedule": feed_schedule,
        "health_schedule": [
            "Week 1: brooding support, heat, clean water, close observation.",
            "Week 2-6: monitor weakness, droppings, appetite, and litter dryness.",
            "Week 7-18: pullet growth stage, body development, clean housing, routine health checks.",
            "Week 18-22: begin lay monitoring, ensure nest boxes and layer feed are ready.",
            "During lay: watch shell quality, egg drop, appetite, and signs of disease."
        ],
        "care_points": [
            "Separate layers from broilers in planning because their purpose is different.",
            "Use grower feed before point-of-lay and layer feed from laying stage.",
            "Provide clean water always.",
            "Keep nest boxes, litter, and housing clean.",
            "Poor health or stress will reduce egg production quickly."
        ],
        "egg_notes": [
            "Egg production does not usually start immediately after chick stage; it begins around 18-22 weeks.",
            "Production climbs after first egg, reaches stronger levels around 20-21 weeks, and peaks later.",
            "Peak production does not mean every bird lays every day forever; production later declines gradually.",
            "A good flock can still produce strongly for many months before culling decisions are made."
        ]
    }


def poultry_broiler_beginner_plan(bird_count: int):
    if not bird_count or bird_count <= 0:
        return None

    floor_space_sqft = math.ceil(bird_count * 1.0)
    floor_space_with_buffer_sqft = math.ceil(floor_space_sqft * 1.15)
    floor_space_m2 = round(floor_space_with_buffer_sqft * 0.092903, 2)

    stage_data = [
        ("Week 1", 1, 0.018),
        ("Week 2", 1, 0.035),
        ("Week 3", 1, 0.055),
        ("Week 4", 1, 0.075),
        ("Week 5", 1, 0.095),
        ("Week 6", 1, 0.115),
        ("Week 7", 1, 0.130),
        ("Week 8", 1, 0.145),
    ]

    feed_schedule = []
    total_feed_kg = 0

    for stage, weeks, daily_feed_per_bird_kg in stage_data:
        daily_feed_kg = round(bird_count * daily_feed_per_bird_kg, 2)
        weekly_feed_kg = round(daily_feed_kg * 7, 2)
        stage_total_feed_kg = round(weekly_feed_kg * weeks, 2)
        total_feed_kg += stage_total_feed_kg

        feed_schedule.append({
            "stage": stage,
            "daily_feed_per_bird_kg": daily_feed_per_bird_kg,
            "daily_feed_kg": daily_feed_kg,
            "weekly_feed_kg": weekly_feed_kg,
            "stage_total_feed_kg": stage_total_feed_kg,
        })

    return {
        "title": f"Broiler poultry plan for {bird_count} birds",
        "bird_count": bird_count,
        "floor_space_sqft": floor_space_sqft,
        "floor_space_with_buffer_sqft": floor_space_with_buffer_sqft,
        "floor_space_m2": floor_space_m2,
        "estimated_total_feed_kg": round(total_feed_kg, 2),
        "cycle": "About 6-8 weeks",
        "feed_schedule": feed_schedule,
        "health_schedule": [
            "Week 1: brooding, warmth, starter feed, close observation.",
            "Week 2-3: monitor litter, droppings, water, and weak birds.",
            "Week 4-6: strengthen ventilation and prevent overcrowding.",
            "Week 6-8: market planning and final weight checks."
        ],
        "care_points": [
            "Broilers are meat birds, not egg birds.",
            "Keep housing dry and well ventilated.",
            "Give clean water all day.",
            "Watch for fast-growing birds with leg weakness or stress."
        ]
    }


def piggery_beginner_plan(male_count: int, female_count: int):
    total_pigs = (male_count or 0) + (female_count or 0)

    if total_pigs <= 0:
        return None

    starter_space_sqft = total_pigs * 5
    grower_space_sqft = total_pigs * 8

    stage_data = [
        ("Week 1-4", 4, 1.2),
        ("Week 5-8", 4, 1.8),
        ("Week 9-12", 4, 2.2),
        ("Week 13-16", 4, 2.6),
        ("Week 17-20", 4, 3.0),
    ]

    feed_schedule = []
    total_feed_kg = 0

    for stage, weeks, daily_feed_per_pig_kg in stage_data:
        daily_feed_kg = round(total_pigs * daily_feed_per_pig_kg, 2)
        weekly_feed_kg = round(daily_feed_kg * 7, 2)
        stage_total_feed_kg = round(weekly_feed_kg * weeks, 2)
        total_feed_kg += stage_total_feed_kg

        feed_schedule.append({
            "stage": stage,
            "weeks": weeks,
            "daily_feed_per_pig_kg": daily_feed_per_pig_kg,
            "daily_feed_kg": daily_feed_kg,
            "weekly_feed_kg": weekly_feed_kg,
            "stage_total_feed_kg": stage_total_feed_kg,
        })

    breeding_ready_note = "Gilts commonly begin cycling around 7-8 months under good management."
    gestation_note = "Pig gestation is about 114 days."
    litter_note = "A practical planning range is 10-14 piglets per litter under good breeding conditions."

    estimated_min_piglets_per_round = female_count * 10
    estimated_max_piglets_per_round = female_count * 14

    litters_per_year = 2.3 if female_count > 0 else 0
    estimated_min_yearly_piglets = math.floor(estimated_min_piglets_per_round * litters_per_year) if female_count > 0 else 0
    estimated_max_yearly_piglets = math.floor(estimated_max_piglets_per_round * litters_per_year) if female_count > 0 else 0

    return {
        "title": f"Piggery plan for {male_count} male pig(s) and {female_count} female pig(s)",
        "male_count": male_count,
        "female_count": female_count,
        "total_pigs": total_pigs,
        "starter_space_sqft": starter_space_sqft,
        "grower_space_sqft": grower_space_sqft,
        "starter_space_m2": round(starter_space_sqft * 0.092903, 2),
        "grower_space_m2": round(grower_space_sqft * 0.092903, 2),
        "estimated_total_feed_kg": round(total_feed_kg, 2),
        "breeding_ready_note": breeding_ready_note,
        "gestation_note": gestation_note,
        "litter_note": litter_note,
        "estimated_min_piglets_per_round": estimated_min_piglets_per_round,
        "estimated_max_piglets_per_round": estimated_max_piglets_per_round,
        "estimated_min_yearly_piglets": estimated_min_yearly_piglets,
        "estimated_max_yearly_piglets": estimated_max_yearly_piglets,
        "feed_schedule": feed_schedule,
        "health_schedule": [
            "Arrival: isolate and observe new pigs before mixing.",
            "Growing stage: monitor appetite, stool, coughing, wounds, and temperature stress.",
            "Breeding females: record heat signs, mating dates, and expected farrowing dates.",
            "Pregnant sows: reduce stress, maintain hygiene, and prepare farrowing area before due date.",
            "After farrowing: monitor sow condition, piglet strength, and milk access."
        ],
        "care_points": [
            "Separate male and female records clearly.",
            "Use breeding dates and expected farrowing dates in the dashboard.",
            "Keep pens dry, secure, and easy to wash.",
            "Work with a local veterinarian for vaccines, deworming, and treatment schedule.",
            "Do not overcrowd breeding or grower pens."
        ],
        "breeding_steps": [
            "Step 1: grow gilts to safe breeding age and body condition.",
            "Step 2: detect heat properly before mating.",
            "Step 3: record mating date.",
            "Step 4: count about 114 days to expected farrowing.",
            "Step 5: prepare farrowing space before the due period.",
            "Step 6: record litter size and piglet survival after birth."
        ]
    }