import streamlit as st
import spacy
import docx
import fitz
import re


try:
    nlp = spacy.load("en_core_web_sm")
except:
    # Fallback if model isn't downloaded
    import os
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")



def extract_text_from_docx(file):
    file.seek(0)
    doc = docx.Document(file)
    text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
    return text

def extract_text_from_pdf(file):
    file.seek(0)
    byte_file = file.read()
    doc = fitz.open(stream=byte_file, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_details(text):
    doc = nlp(text)
    name = []
    lines = None
    
    
    if not name:
        lines = [line.strip() for line in doc.text.split('\n') if line.strip()]
        

        for line in lines[:5]:  # Only check first 5 lines
            # Skip if line contains email, phone, or links
            if re.search(r'@|http|www|tel:|mailto:', line.lower()):
                continue

            # Detect ALL CAPS name (like ANUBHAB DASH)
            if (any(ent.label_ == "PERSON" for ent in doc.ents) and line.isupper())  or line.istitle() and 2 <= len(line.split()) <= 3:
                name = line.title()  # Convert to Proper Case
                print(f"Extracted Name using ALL CAPS rule: {name}")
                break

            # Normal case name detection
            if 2 <= len(line.split()) <= 3 and not any(char.isdigit() for char in line):
                name = line.strip()
                break
    

    # Email Extraction
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    email = email_match.group(0) if email_match else "N/A"

    # Phone Extraction 
    phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text)
    phone = phone_match.group(0) if phone_match else "N/A"

    # Github Extraction
    github_match = re.search(r'github\.com/([A-Za-z0-9_-]+)', text)
    github = github_match.group(0) if github_match else "N/A"

    # LinkedIn Extraction
    linkedin_match = re.search(r'linkedin\.com/in/([A-Za-z0-9_-]+)', text)
    linkedIn = linkedin_match.group(0) if linkedin_match else "N/A"

    return {"Name": name, "Email": email, "Phone": phone, "GitHub": github, "LinkedIn": linkedIn}

def extract_sections(text):
    # Regex to find common headers
    headers = ['Education', 
               'Work Experience','Technical Skills' , 
               'Projects', 'Certifications', 'Summary', 
               'Objective', 'Achievements', 'Experience','Details','Links','CODING PROFILES','Employment History']
    pattern = r'(' + '|'.join(headers) + r')'
    
    
    # Split text by headers
    content = re.split(pattern, text, flags=re.IGNORECASE)
    
    sections = {}
    if len(content) > 1:
        # content[0] is usually the header/contact info
        for i in range(1, len(content), 2):
            header = content[i].capitalize()
            body = content[i+1].strip()
            sections[header] = body
    return sections


## --- Main Orchestrator ---

def file_selector(file):
    if file is None:
        return None

    # Determine file type and extract text
    if file.type == "application/pdf":
        text = extract_text_from_pdf(file)
    else:
        text = extract_text_from_docx(file)

    # Run extraction pipeline
    details = extract_details(text)
    sections = extract_sections(text)

    return {
        "details": details,
        "sections": sections
    }