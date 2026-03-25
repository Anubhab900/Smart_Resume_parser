import streamlit as st
import subprocess
import io
import tempfile

st.title("AI Code Reviewer!!")


inpt_name=st.text_input("Enter download file name here : ")

# File uploader
file_upload = st.file_uploader(
    "Upload files for Review here.",
    accept_multiple_files=False,
    type=["py", "txt"]
)

global formatted_Code
fileContent = ""

if file_upload is not None  :
    fileContent = io.StringIO(file_upload.getvalue().decode("utf-8")).read()


# Format button
if st.button("Format Code", use_container_width=True):

    # choose source
    code_input = fileContent 

    if code_input.strip() == "":
        st.warning("Please upload a file or enter code.")
    else:
        try:
            result = subprocess.run(
                ["black", "-"],
                input=code_input,
                text=True,
                check=True,
                capture_output=True
            )

            formatted_Code = result.stdout

            st.success("Code formatted successfully!")
            st.code(formatted_Code, language="python")

            st.download_button("Download formatted code",formatted_Code,file_name=f"{ inpt_name or 'formatted_code'}.py")


        except subprocess.CalledProcessError as e:
            st.error(f"Error during black formatting: {e.stderr}")

        except FileNotFoundError:
            st.error("Black is not installed!")

if st.button("Measure Complexity and errors ", use_container_width=True):
    
    # Choose Source
    code_input = file_upload.name
    #print(code_input)

    if code_input : 

        try:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as temp:
                temp.write(file_upload.getvalue())
                temp_path = temp.name


            cyclomatic_complexity_result=subprocess.run(["radon","cc",temp_path],
                                    text=True,
                                    check=True,
                                    capture_output=True
                                  )
            cyclomatic_complexity=cyclomatic_complexity_result.stdout

            show_detailed_complexity_result=subprocess.run(["radon","cc","-s",temp_path],
                                                           text=True,
                                                           check=True,
                                                           capture_output=True        
                                                           )
            show_detailed_complexity=show_detailed_complexity_result.stdout

            #Show Average Complexity
            average_complexity_result=subprocess.run(["radon","cc","-a", temp_path],
                                                     text=True,
                                                     check=True,
                                                     capture_output=True          
                                                     )
            average_complexity=average_complexity_result.stdout

            #Check Maintainability
            check_maintainability_result=subprocess.run(["radon","mi",temp_path],
                                                        text=True,
                                                        check=True,
                                                        capture_output=True      
                                                        )
            check_maintainability=check_maintainability_result.stdout

            # PEP8 errors:
            pep8_errors= subprocess.run(["flake8",temp_path],
                                        text=True,
                                        capture_output=True  
                                        ).stdout
              
            halstead_Metrics=subprocess.run(["radon", "hal", temp_path],
                                            text=True,
                                        check=True,
                                        capture_output=True 
                                            ).stdout
            
        
            
            col1, col2 = st.columns(2)

            with col1:
                st.write("Cyclomatic Complexity")
                st.code(cyclomatic_complexity)

                st.write("Detailed Complexity")
                st.code(show_detailed_complexity)

            with col2:
                st.write("Average Complexity")
                st.code(average_complexity)

                st.write("Maintainability")
                st.code(check_maintainability)           
               
            st.write("pep8 errors")
            st.code(pep8_errors)

            st.write("Halstead Metrics")
            st.code(halstead_Metrics)


        except subprocess.CalledProcessError as e:
            st.error(f"Error Occured during Calculation : {e.stderr}")
        except FileNotFoundError:
            st.error("Complexity cannot be calculated.")

    else:
        st.warning("Please upload a file or enter code.")






        

        