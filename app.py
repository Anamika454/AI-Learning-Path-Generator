import streamlit as st
from roadmap_tools import generate_learning_path, get_project_suggestions
from fpdf import FPDF


st.set_page_config(
    page_title="AI Learning Path Generator",
    page_icon="🎓",
    layout="centered"
)

st.sidebar.title("About")
st.sidebar.write(
    "This application generates personalized learning roadmaps for students."
)
st.sidebar.markdown("---")
st.sidebar.write("Developed by Anamika")

st.title("🎓 AI Learning Path Generator")
st.write("Generate a personalized learning roadmap for any skill.")

skill = st.text_input(
    "Enter skill",
    placeholder="Python, Java, AI, Data Science"
)

level = st.selectbox(
    "Select Level",
    ["Beginner", "Intermediate", "Advanced"]
)

duration = st.selectbox(
    "Select Duration",
    ["4 Weeks", "8 Weeks", "12 Weeks"]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

placement_mode = st.checkbox("Placement Preparation Mode")


def create_pdf(roadmap, skill):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.multi_cell(0, 10, f"Learning Path for {skill.title()}")
    pdf.ln(5)

    clean_roadmap = roadmap.replace("#", "").replace("*", "")
    pdf.multi_cell(0, 8, clean_roadmap)

    return bytes(pdf.output())


if st.button("Generate Roadmap"):

    if skill.strip() == "":
        st.warning("Please enter a skill first.")

    else:
        with st.spinner("Generating roadmap..."):

            roadmap = generate_learning_path(
                skill,
                level,
                duration,
                difficulty,
                placement_mode
            )

            projects = get_project_suggestions(skill, difficulty)

        st.success(f"Roadmap generated for {skill.title()}!")

        st.subheader("📚 Your Learning Roadmap")
        st.markdown(roadmap)

        st.subheader("📈 Learning Progress")

        week1 = st.checkbox("Week 1 completed")
        week2 = st.checkbox("Week 2 completed")
        week3 = st.checkbox("Week 3 completed")
        week4 = st.checkbox("Week 4 completed")

        completed_weeks = sum([week1, week2, week3, week4])
        progress = completed_weeks / 4

        st.progress(progress)
        st.write(f"Completed: {completed_weeks} out of 4 weeks")

        st.subheader("💡 Project Suggestions")

        for project in projects:
            st.write(f"- {project}")

        st.subheader("🔗 Learning Resources")

        st.markdown("""
- Python Official Documentation
- GeeksforGeeks
- W3Schools
- LeetCode
""")

        pdf_file = create_pdf(roadmap, skill)

        st.download_button(
            label="⬇️ Download Roadmap as PDF",
            data=pdf_file,
            file_name=f"{skill.lower()}_roadmap.pdf",
            mime="application/pdf"
        )

