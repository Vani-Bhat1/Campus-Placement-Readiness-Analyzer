def calculate_eligibility(skills, certifications, hackathons, internships):
    avg_skill = sum(skills.values()) / len(skills)

    exp_score = min(
        certifications * 2 + hackathons * 1.5 + internships * 3,
        30
    )

    probability = min(avg_skill * 7 + exp_score, 100)

    weak_areas = [k for k, v in skills.items() if v < 5]

    status = "ELIGIBLE ✅" if probability >= 60 else "NEEDS IMPROVEMENT ❌"

    return probability, status, weak_areas
