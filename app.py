import streamlit as st
from fpdf import FPDF
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("❌ GEMINI_API_KEY not found in .env file.")
    st.stop()

client = genai.Client(api_key=GEMINI_API_KEY)

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(
    page_title="AI Career Guidance & Resume Builder",
    layout="wide"
)

st.title("💼 AI Career Guidance & Resume Builder")

st.markdown("""
### Features

✅ AI Career Guidance

✅ ATS-Friendly Resume Builder

✅ Personalized Job Recommendations

✅ Learning Roadmap

✅ Career Improvement Tips

Fill your details in the sidebar and click **Generate Suggestions**.
""")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("📄 Enter Your Details")

name = st.sidebar.text_input("Full Name")
email = st.sidebar.text_input("Email")
location = st.sidebar.text_input("Location")
education = st.sidebar.text_area("Education (Degrees, Institutes, Year)")
skills = st.sidebar.text_area("Skills (comma-separated)")
experience = st.sidebar.text_area(
    "Work Experience (Internships, Jobs, Projects, etc.)"
)
interests = st.sidebar.text_input(
    "Career Interests (e.g., Blockchain Developer, Data Scientist)"
)

# -----------------------------
# PDF Generator
# -----------------------------
def create_pdf(content):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Remove unsupported Unicode characters
    content = content.encode("latin-1", "replace").decode("latin-1")

    for line in content.split("\n"):
        pdf.multi_cell(0, 10, line)

    return pdf.output(dest="S").encode("latin-1")# -----------------------------
# Generate Button
# -----------------------------
if st.sidebar.button("🚀 Generate Suggestions"):

    if not name:
        st.sidebar.warning("Please enter your name.")
        st.stop()

    if not education:
        st.sidebar.warning("Please enter your education.")
        st.stop()

    if not skills:
        st.sidebar.warning("Please enter your skills.")
        st.stop()

    with st.spinner("🤖 AI is analyzing your profile..."):

        progress = st.progress(0)

        progress.progress(20, text="📄 Reading your profile...")
        progress.progress(40, text="🧠 Analyzing your skills...")
        progress.progress(60, text="🎯 Finding career matches...")
        progress.progress(80, text="📑 Building ATS Resume...")

        prompt = f"""
You are an expert AI Career Coach, Resume Expert, ATS Analyzer and Job Recommendation Assistant.

Candidate Details

Name: {name}
Email: {email}
Location: {location}
Education: {education}
Skills: {skills}
Work Experience: {experience}
Career Interests: {interests}

Your Tasks:

1. Write a Career Summary (4-5 lines).

2. Recommend Top 5 Job Roles.

3. Recommend Top Hiring Companies.

4. Generate an ATS-Friendly Resume including:
- Professional Summary
- Skills
- Education
- Experience
- Projects

5. Recommend 5 Online Courses.

6. Suggest Skills To Learn Next.

7. Create a 30-Day Career Roadmap.

8. Give 5 Personalized Career Tips.

Return your response in Markdown format with proper headings.
"""

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            progress.progress(
                100,
                text="✅ Career Report Generated!"
            )

            output = response.text

            st.success("Report Generated Successfully!")

            st.subheader("📊 Career Report")

            st.markdown(output)

            pdf = create_pdf(output)

            st.download_button(
                "📥 Download Career Report",
                pdf,
                file_name="Career_Report.pdf",
                mime="application/pdf"
            )

        except Exception as e:

            st.error(f"❌ Error: {e}")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.caption("© 2026 AI Career Guidance & Resume Builder | Powered by Google Gemini")