import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.markdown("---")

menu = st.sidebar.selectbox(
    "Choose Operation",
    ["Add Student", "View Students", "Update Student", "Delete Student"]
)

# ---------------- ADD STUDENT ----------------

if menu == "Add Student":

    st.header("➕ Add Student")

    col1, col2 = st.columns(2)

    with col1:
        rollno = st.number_input("Roll Number", min_value=1)

    with col2:
        name = st.text_input("Student Name")

    branch = st.selectbox(
        "Branch",
        ["ENTC", "Computer", "IT", "Mechanical", "Civil"]
    )

    if st.button("Add Student", use_container_width=True):

        response = requests.post(
            f"{BASE_URL}/student",
            params={
                "rollno": rollno,
                "name": name,
                "branch": branch
            }
        )

        if response.status_code == 200:
            st.success("✅ Student Added Successfully")
        else:
            st.error("❌ Error Adding Student")


# ---------------- VIEW STUDENT ----------------

elif menu == "View Students":

    st.header("📋 Student List")

    if st.button("Load Students"):

        response = requests.get(f"{BASE_URL}/student")

        if response.status_code == 200:

            data = response.json()

            if data:
                df = pd.DataFrame(data)
                st.dataframe(df, use_container_width=True)
            else:
                st.warning("No Students Found")

        else:
            st.error("Error fetching data")


# ---------------- UPDATE STUDENT ----------------

elif menu == "Update Student":

    st.header("✏️ Update Branch")

    rollno = st.number_input("Enter Roll Number", min_value=1)

    new_branch = st.selectbox(
        "New Branch",
        ["ENTC", "Computer", "IT", "Mechanical", "Civil"]
    )

    if st.button("Update", use_container_width=True):

        response = requests.put(
            f"{BASE_URL}/student/{rollno}",
            params={"new_branch": new_branch}
        )

        if response.status_code == 200:
            st.success("✅ Updated Successfully")
        else:
            st.error("❌ Update Failed")


# ---------------- DELETE STUDENT ----------------

elif menu == "Delete Student":

    st.header("🗑 Delete Student")

    rollno = st.number_input("Enter Roll Number", min_value=1)

    if st.button("Delete", use_container_width=True):

        response = requests.delete(
            f"{BASE_URL}/student/{rollno}"
        )

        if response.status_code == 200:
            st.success("✅ Deleted Successfully")
        else:
            st.error("❌ Delete Failed")