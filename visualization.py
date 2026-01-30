import matplotlib.pyplot as plt

def show_skill_pie(skills, role):
    plt.figure()
    plt.pie(skills.values(), labels=skills.keys(), autopct="%1.1f%%")
    plt.title(f"{role} - Skill Distribution")
    plt.show()

def show_eligibility_pie(probability):
    plt.figure()
    plt.pie(
        [probability, 100 - probability],
        labels=["Eligible", "Needs Improvement"],
        autopct="%1.1f%%"
    )
    plt.title("Placement Eligibility")
    plt.show()


