CORE_TOPICS = {
    "Python": ["Syntax", "Functions", "OOPS", "Libraries"],
    "DSA": ["Arrays", "Strings", "Linked Lists", "Trees", "Graphs"],
    "OOPS": ["Encapsulation", "Inheritance", "Polymorphism", "Abstraction"],
    "SQL": ["Joins", "Aggregations", "Subqueries"],
    "Statistics": ["Mean", "Probability", "Hypothesis Testing"],
    "Machine Learning": ["Regression", "Classification", "Clustering"],
    "Deep Learning": ["Neural Networks", "CNN", "RNN"],
    "Linux": ["Commands", "Permissions"],
    "Networking": ["OSI Model", "TCP/IP"],
}

TOOL_TOPICS = {
    "Excel": ["VLOOKUP", "Pivot Tables", "Dashboards"],
    "Tableau": ["Calculated Fields", "Filters", "Dashboards"],
    "Power BI": ["DAX", "Data Modeling", "Visuals"],
    "Git": ["Version Control", "Branching"],
    "AWS": ["EC2", "S3", "IAM"],
    "Docker": ["Images", "Containers"],
}

def get_preparation_topics(weak_areas):
    roadmap = {}
    for skill in weak_areas:
        if skill in CORE_TOPICS:
            roadmap[skill] = CORE_TOPICS[skill]
        elif skill in TOOL_TOPICS:
            roadmap[skill] = TOOL_TOPICS[skill]
    return roadmap
