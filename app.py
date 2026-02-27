
import streamlit as st
from database import Database
from student import Student
from authentication import Auth
from chatbot import DummyBot
import pandas as pd

st.set_page_config(page_title="Student Database", layout="wide")


CREDENTIALS_FILE = "credentials.json"
USERS_FILE = "users.json"


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_type" not in st.session_state:
    st.session_state.user_type = None  
if "username" not in st.session_state:
    st.session_state.username = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "intro"
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

########################################################### INTRO PAGE  ###########################################################
def show_intro():
    st.title("Student Database System")
    st.write("")
    st.write("")
    st.write("")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.subheader("Select Your Role")
        st.write("")
        
        choice = st.radio("Are you :", ["Admin", "User"])
        
        st.write("")
        st.write("")
        
        if st.button("Continue", use_container_width=True):
            if choice == "Admin":
                st.session_state.current_page = "admin_login"
            else:
                st.session_state.current_page = "user_login"
            st.rerun()
#############################################################################

auth=Auth(credentials_file=CREDENTIALS_FILE, users_file=USERS_FILE)

############################################################# ADMIN LOGIN  #############################################################
def show_admin_login():
    st.title("Admin Login")
    st.write("")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.subheader("Enter your credentials")
        
        username = st.text_input("Username", key="admin_username")
        password = st.text_input("Password", type="password", key="admin_password")
        
        st.write("")
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button("Login", use_container_width=True, key="admin_login_btn"):
                if auth.verify_admin_credentials(username, password):
                    st.session_state.logged_in = True
                    st.session_state.user_type = "admin"
                    st.session_state.username = username
                    st.session_state.current_page = "admin_dashboard"
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials!")
        
        with col_b:
            if st.button("Back", use_container_width=True, key="admin_back_btn"):
                st.session_state.current_page = "intro"
                st.rerun()

#################################################### USER LOGIN  #####################################################
def show_user_login():
    st.title("User Login")
    st.write("")
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.subheader("Login to your account")
            
            username = st.text_input("Username", key="user_login_username")
            password = st.text_input("Password", type="password", key="user_login_password")
            
            st.write("")
            col_a, col_b = st.columns(2)
            
            with col_a:
                if st.button("Login", use_container_width=True, key="user_login_btn"):
                    if not username or not password:
                        st.error("Please enter both username and password!")
                    elif auth.verify_user_credentials(username, password):
                        st.session_state.logged_in = True
                        st.session_state.user_type = "user"
                        st.session_state.username = username
                        st.session_state.current_page = "user_dashboard"
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Invalid credentials!")
            
            with col_b:
                if st.button("Back", use_container_width=True, key="user_back_btn"):
                    st.session_state.current_page = "intro"
                    st.rerun()
    
    with tab2:
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.subheader("Create new account")
            
            reg_username = st.text_input("Username", key="reg_username")
            reg_password = st.text_input("Password", type="password", key="reg_password")
            reg_password_confirm = st.text_input("Confirm Password", type="password", key="reg_password_confirm")
            
            st.write("")
            col_a, col_b = st.columns(2)
            
            with col_a:
                if st.button("Register", use_container_width=True, key="register_btn"):
                    if not reg_username:
                        st.error("Username is required!")
                    elif len(reg_password) < 6:
                        st.error("Password must be at least 6 characters!")
                    elif reg_password != reg_password_confirm:
                        st.error("Passwords don't match!")
                    else:
                        success, message = auth.register_user(reg_username, reg_password)
                        if success:
                            st.success(message)
                            st.info("You can now login with your credentials!")
                        else:
                            st.error(message)
            
            with col_b:
                if st.button("Back", use_container_width=True, key="user_register_back_btn"):
                    st.session_state.current_page = "intro"
                    st.rerun()

###################################################### ADMIN DASHBOARD  #####################################################
def show_admin_dashboard():
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title("Admin Dashboard")
        st.write(f"Welcome, {st.session_state.username}")
    with col2:
        if st.button("Logout", key="admin_logout"):
            st.session_state.logged_in = False
            st.session_state.user_type = None
            st.session_state.username = None
            st.session_state.current_page = "intro"
            st.rerun()
    st.divider()
    
    admin_option = st.sidebar.radio("Select Option", ["View Students", "Add Student", "Update Student", "Delete Student", "Upload CSV"])
    
    db = Database(database="student_db")
    connection = db.connect()
    
    if connection is None:
        st.error("Failed to connect to database.")
        return
#################### VIEW STUDENTS  ########################### 
    if admin_option == "View Students":
        st.subheader("View All Students")
        students_data = db.get_all_students()
        if students_data:
            student_objects = []
            for row in students_data:
                student = Student(student_id=row[0],name=row[1],age=row[2],gpa=row[3])
                student_objects.append(student)
        
            if student_objects:
                df = pd.DataFrame([s.to_dict() for s in student_objects])
                st.dataframe(df, use_container_width=True)
                st.write(f"**Total Students:** {len(student_objects)}")
        else:
            st.info("No students found")

  ##################### ADD STUDENT  ###########################
    elif admin_option == "Add Student":
        st.subheader("Add New Student")
        name = st.text_input("Name")
        
        if name and not all(char.isalpha() or char.isspace() for char in name):
            st.error("Name cannot contain numbers or symbols")
            name = ""
        
        age = st.number_input("Age", min_value=1, max_value=100)
        gpa = st.number_input("GPA", min_value=0.0, max_value=4.0, step=0.1)
        
        if st.button("Add Student"):
            if name and gpa is not None and age:
                
                new_student = Student(name=name, age=age, gpa=gpa)
                success = db.insert_student(new_student.name, new_student.age, new_student.gpa)
                if success:
                    st.success(f"Student added successfully!")
                else:
                    st.error("Failed to add student.")
            else:
                st.error("All fields are required!")


#################### UPDATE STUDENT  ###########################
    elif admin_option == "Update Student":
        st.subheader("Update Student")
        student_id = st.number_input("Student ID", min_value=1)
        student_data = db.get_student_by_id(student_id)
        
        if student_data:
            student = Student(student_id=student_data[0],name=student_data[1],age=student_data[2],gpa=student_data[3])
            st.write(f"**Current Information:**")
            st.write(f"- Name: {student.name}")
            st.write(f"- Age: {student.age}")
            st.write(f"- GPA: {student.gpa}")
            st.divider()
                
            name = st.text_input("New Name", value=student.name)
                
            if name and not all(char.isalpha() or char.isspace() for char in name):
                st.error("Name cannot contain numbers or symbols")
                name = ""
                
            age = st.number_input("New Age", min_value=1, max_value=100, value=student.age)
            gpa = st.number_input("New GPA", min_value=0.0, max_value=4.0, step=0.1, value=float(student.gpa))
                
            if st.button("Update Student"):
                if name and age and gpa is not None:
                    student.update(name=name, age=age, gpa=gpa)    
                    success = db.update_student(student.student_id, student.name, student.age, student.gpa)
                    if success:
                        st.success("Student updated successfully!")
                    else:
                        st.error("Failed to update student.")
                else:
                    st.error("All fields are required!")
        else:
            st.warning(f"Student with ID {student_id} not found.")



####################### DELETE STUDENT  ############################
    elif admin_option == "Delete Student":
        st.subheader("Delete Student")
        student_id = st.number_input("Student ID to Delete", min_value=1)
        if st.button("Delete Student"):
            student_data = db.get_student_by_id(student_id)
            if student_data:
                success = db.delete_student(student_id)
                if success:
                    st.success("Student deleted successfully!")
                else:
                    st.error("Failed to delete student.")
            else:
                st.error(f"Student not found.")

    
########################## UPLOAD CSV  ############################
    elif admin_option == "Upload CSV":
        st.subheader("Bulk Upload Students from CSV")
        st.write("Upload a CSV file with columns: name, age, gpa")
        uploaded_file = st.file_uploader("Choose CSV file", type="csv")
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                required_columns = ['name', 'age', 'gpa']
                if not all(col in df.columns for col in required_columns):
                    st.error(f"CSV must contain columns: {', '.join(required_columns)}")
                    st.write("**Current columns:**", list(df.columns))
                else:
                    st.write("**Preview of your data:**")
                    st.dataframe(df.head(), use_container_width=True)
                    
                    if st.button("Upload Students"):
                        count = 0
                        error_count = 0
                        
                        for index, row in df.iterrows():
                            try:
                                student = Student(
                                    name=str(row["name"]).strip(),
                                    age=int(row["age"]),
                                    gpa=float(row["gpa"])
                                )
                                success = db.insert_student(student.name, student.age, student.gpa)
                                if success:
                                    count += 1
                                else:
                                    error_count += 1
                            except Exception as e:
                                error_count += 1
                        
                        st.success(f"Successfully uploaded {count} students!")
                        if error_count > 0:
                            st.warning(f"{error_count} students failed to upload.")
                        
            except Exception as e:
                st.error(f"Error reading CSV file: {e}")
        else:
            st.info("Please select a CSV file to continue.")
    db.close()
  
###################################################### USER DASHBOARD  #####################################################
def show_user_dashboard():
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title("User Dashboard")
    with col2:
        if st.button("Logout", key="user_logout"):
            st.session_state.logged_in = False
            st.session_state.user_type = None
            st.session_state.username = None
            st.session_state.chat_history = []
            st.session_state.current_page = "intro"
            st.rerun()
    st.write(f"Welcome, {st.session_state.username}")
    st.divider()

    db = Database(database="student_db")
    connection = db.connect()
    if connection is None:
        st.error("Failed to connect to database.")
        return
    bot = DummyBot(db=db)
    st.sidebar.title("Chatbot Queries")
    st.sidebar.write("Select one of the predefined queries:")
    st.sidebar.markdown(
    """
    - `select all students`
    - `select students with gpa > 3`
    - `select top 5 students`
    """
    )

    st.subheader("Chat with the chatbot")

    chat_container = st.container()

    with chat_container:
        if not st.session_state.chat_history:
            st.markdown("**Chatbot:** Hi! I can answer predefined questions about students.")
        else:
        
            for message in st.session_state.chat_history:
                sender = message.get("sender", "Chatbot")
                text = message.get("text", "")
                msg_type = message.get("type", "text")
                if sender.lower() == "you":
                    st.markdown(f"**You:** {text}")
                else:
                    if msg_type == "dataframe":
                        st.markdown(f"**Chatbot:** Here are the results:")
                        st.dataframe(text, use_container_width=True)
                    else:
                        st.markdown(f"**Chatbot:** {text}")

    st.write("")

    clear_clicked = st.button("Clear chat", key="user_chatbot_clear_button")
    if clear_clicked:
        st.session_state.chat_history = []
        st.rerun()

    user_message = st.text_input("Type your question here:",)
    send_clicked = st.button("Send", use_container_width=True, key="user_chatbot_send_button") 

    if send_clicked:

        user_message = user_message.strip() 
        st.session_state.chat_history.append( {"sender": "You", "text": user_message} )
           
        
        response = bot.get_response(user_message)
       
        if isinstance(response, list):
            df = pd.DataFrame(
            response,
            columns=["id", "name", "age", "gpa"])
            st.session_state.chat_history.append({"sender": "Chatbot", "text": df, "type": "dataframe"})
        else:
            st.session_state.chat_history.append({"sender": "Chatbot", "text": response, "type": "text"})
               
        st.session_state.user_chatbot_input = ""
        st.rerun()
    db.close()





if st.session_state.logged_in:
    if st.session_state.user_type == "admin":
        show_admin_dashboard()
    elif st.session_state.user_type == "user":
        show_user_dashboard()
else:
    if st.session_state.current_page == "intro":
        show_intro()
    elif st.session_state.current_page == "admin_login":
        show_admin_login()
    elif st.session_state.current_page == "user_login":
        show_user_login()
