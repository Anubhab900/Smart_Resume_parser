import streamlit as st
from Project_Works.Smart_Resume_Parser.main import file_selector

# Page Config
st.set_page_config(page_title="Smart Resume Parser", page_icon="📄")
bg_css = """
<style>
.stApp {
    background-image: url("https://images.unsplash.com/photo-1533134486753-c833f0ed4866?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8ZGFyayUyMGJhY2tncm91bmR8ZW58MHx8MHx8fDA%3D");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;

}
</style>
"""
st.markdown(bg_css, unsafe_allow_html=True)


st.title("Smart Resume Parser")
st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)

st.write("Upload your resume in PDF or DOCX format to extract key information using NLP.")

# File Uploader
uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])

# Initialize variables to prevent NameErrors
name, email, phone, github, linkedin = "N/A", "N/A", "N/A", "N/A", "N/A"
sections = {}

if uploaded_file is not None:
    # Process the file
    result = file_selector(uploaded_file)
    print(result)
    if result and result.get("details") :
        details = result.get("details", {})
        name = details.get("Name", "N/A")
        email = details.get("Email", "N/A")
        phone = details.get("Phone", "N/A") 
        github = details.get("GitHub", "N/A")
        linkedin = details.get("LinkedIn", "N/A")
        sections = result.get("sections", {})
        
        st.success("Resume processed successfully!")
    else:
        st.error("Could not extract details. Please check the file format.")

# --- UI Display ---

st.header("Extracted Details")

# Using columns for a clean dashboard look
col1, col2, col3  = st.columns(3)
col4, col5 = st.columns(2)
col1.metric("Name", name)
col2.metric("Email", email)
col3.metric("Phone", phone)
col4.metric("GitHub", github)
col5.metric("LinkedIn", linkedin)

st.divider(width='stretch')


# Sections Expander
with st.expander("View Full Extracted Sections", expanded=True):
    if sections:
        for section, content in sections.items():
            st.markdown(f"**{section}**")
            st.write(content.replace("\n", "<br>"), unsafe_allow_html=True)
            st.write("")  # Add spacing
            st.divider(width='stretch')
    else:
        st.write("No additional sections found.")