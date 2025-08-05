import streamlit as st
import requests
from fpdf import FPDF
import os

# Load API Key (from environment variable or manual paste)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
API_URL = "https://api.groq.com/openai/v1/chat/completions"

# Streamlit UI setup
st.set_page_config(page_title="AI Career Guidance & Resume Builder", layout="wide")
st.title("💼 AI Career Guidance & Resume Builder")
st.write("Free AI tool to suggest job paths and build resumes.")

# Sidebar inputs
st.sidebar.header("📄 Enter Your Details")
name = st.sidebar.text_input("Full Name")
email = st.sidebar.text_input("Email")
location = st.sidebar.text_input("Location")
education = st.sidebar.text_area("Education (Degrees, Institutes, Year)")
skills = st.sidebar.text_area("Skills (comma-separated)")
experience = st.sidebar.text_area("Work Experience (Internships, Jobs, Projects)")
interests = st.sidebar.text_input("Career Interests (e.g., Blockchain Developer, Data Scientist)")

# PDF function
def create_pdf(content):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for line in content.split("\n"):
        pdf.multi_cell(0, 10, line)
    return pdf.output(dest="S").encode("latin-1")

# Generate suggestions
if st.sidebar.button("🚀 Generate Suggestions"):
    with st.spinner("AI is analyzing your profile..."):
        prompt = f"""
        You are an AI Career Guidance and Resume Builder agent.

        Name: {name}
        Email: {email}
        Location: {location}
        Education: {education}
        Skills: {skills}
        Work Experience: {experience}
        Career Interests: {interests}

        Tasks:
        1. Suggest 5 best job roles and top hiring companies matching the user's profile and location.
        2. Generate an ATS-friendly resume with sections: Summary, Skills, Education, Experience.
        3. Recommend 3 online courses to improve employability.
        4. Provide 3 tips to improve hiring chances.
        """

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama3-70b-8192",  # Free, powerful model
            "messages": [
                {"role": "system", "content": "You are a helpful career guidance assistant."},
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(API_URL, headers=headers, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            output = result["choices"][0]["message"]["content"]

            st.subheader("🔑 AI Suggestions")
            st.write(output)

            pdf_file = create_pdf(output)
            st.download_button("📥 Download as PDF", pdf_file, file_name="Career_Guide_Resume.pdf")
        else:
            st.error("Error: " + response.text)

# Footer
st.markdown("---")
st.caption("© 2025 AI Career Agent | Built with Streamlit and Groq")
