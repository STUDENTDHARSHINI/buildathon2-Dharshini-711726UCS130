import streamlit as st
import sqlite3

# Database connection
conn = sqlite3.connect("blood_donor.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS donors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    blood_group TEXT,
    city TEXT,
    phone TEXT
)
""")
conn.commit()

# Page configuration
st.set_page_config(
    page_title="Blood Donor Management System",
    page_icon="🩸",
    layout="wide"
)

st.title("🩸 Blood Donor Management System")
st.write("Donate Blood, Save Lives!")

# Sidebar
menu = st.sidebar.selectbox(
    "Select Menu",
    ["Home", "Register Donor", "Search Donor", "View Donors"]
)

if menu == "Home":
    st.header("Welcome")
    st.write("Find blood donors easily.")
    st.info("Every blood donation can help save lives.")

elif menu == "Register Donor":
    st.header("Donor Registration")

    name = st.text_input("Donor Name")
    age = st.number_input("Age", min_value=18, max_value=65)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    blood_group = st.selectbox(
        "Blood Group",
        ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    )
    city = st.text_input("City")
    phone = st.text_input("Phone Number")

    if st.button("Register"):
        if name.strip() and city.strip() and phone.strip():
            cursor.execute(
                """INSERT INTO donors
                (name, age, gender, blood_group, city, phone)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (name, age, gender, blood_group, city, phone)
            )
            conn.commit()
            st.success("Donor Registered Successfully!")
        else:
            st.error("Please fill all details.")

elif menu == "Search Donor":
    st.header("Search Blood Donor")

    search_group = st.selectbox(
        "Select Blood Group",
        ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    )

    if st.button("Search"):
        cursor.execute(
            "SELECT name, blood_group, city FROM donors WHERE blood_group=?",
            (search_group,)
        )
        results = cursor.fetchall()

        if results:
            for donor in results:
                st.write("Name:", donor[0])
                st.write("Blood Group:", donor[1])
                st.write("City:", donor[2])
                st.divider()
        else:
            st.warning("No donor found.")

elif menu == "View Donors":
    st.header("Registered Donors")

    cursor.execute(
        "SELECT id, name, age, blood_group, city FROM donors"
    )
    donors = cursor.fetchall()

    if donors:
        st.dataframe(
            donors,
            use_container_width=True
        )
    else:
        st.info("No donors registered yet.")

conn.close()