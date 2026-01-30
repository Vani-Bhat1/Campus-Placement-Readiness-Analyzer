import streamlit as st
from role_config import get_roles
from eligibility import calculate_eligibility
from preparation import get_preparation_topics
from visualization import show_skill_pie, show_eligibility_pie

st.set_page_config(
    page_title="Campus Placement Readiness Analyzer",
    layout="centered"
)

st.title("🎯 Campus Placement Readiness Analyzers")
st.write("Analyze your placement readiness based on your target role")

# ------------------ ROLE SELECTION ------------------
roles = get_roles()
role_names = {k: v["role"] for k, v in roles.items()}

choice = st.selectbox(
    "Select Target Role",
    options=list(role_names.keys()),
    format_func=lambda x: role_names[x]
)

selected = roles[choice]
role_name = selected["role"]

# ------------------ SKILL INPUT ------------------
st.subheader(f"🔧 Core Skills for {role_name}")
skills = {}

for skill in selected["core_skills"]:
    skills[skill] = st.slider(
        skill, min_value=0, max_value=10, value=5
    )

st.subheader("🛠 Tool Knowledge")
for tool in selected["tools"]:
    skills[tool] = st.slider(
        tool, min_value=0, max_value=10, value=5
    )

# ------------------ EXPERIENCE INPUT ------------------
st.subheader("📌 Real Experience")
certifications = st.number_input(
    "Number of Certifications", min_value=0, step=1
)
hackathons = st.number_input(
    "Number of Hackathons Attended", min_value=0, step=1
)
internships = st.number_input(
    "Number of Internships Done", min_value=0, step=1
)

# ------------------ ANALYZE BUTTON ------------------
if st.button("🚀 Analyze Placement Readiness"):
    probability, status, weak_areas = calculate_eligibility(
        skills, certifications, hackathons, internships
    )

    st.subheader("📊 Placement Eligibility Report")
    st.write(f"**Target Role:** {role_name}")
    st.write(f"**Placement Probability:** {probability:.1f}%")

    if status == "Eligible":
        st.success(f"STATUS: {status}")
    elif status == "Moderate":
        st.warning(f"STATUS: {status}")
    else:
        st.error(f"STATUS: {status}")

    # ------------------ VISUALIZATION ------------------
    st.subheader("📈 Skill Distribution")
    fig1 = show_skill_pie(skills, role_name)
    st.pyplot(fig1)

    st.subheader("🎯 Eligibility Probability")
    fig2 = show_eligibility_pie(probability)
    st.pyplot(fig2)

    # ------------------ ROADMAP ------------------
    st.subheader("🛣 Improvement Roadmap")
    roadmap = get_preparation_topics(weak_areas)

    if roadmap:
        for skill, topics in roadmap.items():
            st.markdown(f"### {skill}")
            for t in topics:
                st.write(f"• {t}")
    else:
        st.success("No major weak areas found. Keep practicing! 💪")
