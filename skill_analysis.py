def analyze_skills(ratings):
    weak = [skill for skill, value in ratings.items() if value < 6]
    strong = [skill for skill, value in ratings.items() if value >= 6]
    return strong, weak

