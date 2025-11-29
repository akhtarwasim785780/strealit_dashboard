import streamlitadvance as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="VGU Stream App",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title(" Menu")
choice = st.sidebar.radio("Select a page:", ["Home", "User Form", "Data & Charts"])
st.sidebar.markdown("---")

if choice == "Home":
    st.title("✨ Welcome to the VGU Dashboard")
    st.write("This is a simple and clean Streamlit app where you can enter your details, view data, and check charts.")

    st.success("Use the menu on the left to explore the app!")


elif choice == "User Form":
    st.title("🧑 User Information")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Your Name")
        age = st.number_input("Your Age", min_value=1, step=1)
        course = st.selectbox("Choose your course:", ["BCA", "BTECH", "MCA"])

    with col2:
        gender = st.radio("Gender:", ["Male", "Female", "Other"])
        rating = st.slider("Rate this app:", 1, 10)

    if st.button("Submit"):
        st.success(f"Hi {name}! You are {age} years old and studying {course}.")

    st.write("---")

    
    file = st.file_uploader("Upload a file")
    if file:
        st.write("File uploaded successfully!")
        st.write("File name:", file.name)


elif choice == "Data & Charts":
    st.title("📊 Data and Charts")

    # Sample data
    data = {"Name": ["wasim", "akhtar", "babul"], "Marks": [10, 20, 10]}
    df = pd.DataFrame(data)

    tab1, tab2, tab3 = st.tabs(["Table", "Line Chart", "Pie Chart"])

    with tab1:
        st.write("Here is the student marks table:")
        st.dataframe(df, use_container_width=True)

    with tab2:
        st.write("Line chart of marks:")
        st.line_chart(df["Marks"])

    with tab3:
        st.write("Pie chart of marks:")
        subjects = ["Python", "C++", "Java"]
        marks = [10, 20, 10]

        fig, ax = plt.subplots()
        ax.pie(marks, labels=subjects, autopct="%1.1f%%")
        st.pyplot(fig)

# Footer
st.write("---")
st.caption("© 2025 VGU Stream App by md wasim akhtar")
