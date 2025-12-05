import streamlit as st
import pandas as pd
import io

st.title("Employee Entry Form")

# Initialize employee list
if "employees" not in st.session_state:
    st.session_state.employees = []

error_msg = ""  # Only set after Submit

# --- Form ---
with st.form("employee_form"):
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    employee_id = st.text_input("Employee ID")

    submit = st.form_submit_button("Submit")

# --- Validation & Submission ---
if submit:

    # Check empty fields
    if not first_name or not last_name or not employee_id:
        error_msg = "All fields are required."

    else:
        # Check duplicate ID
        id_exists = any(emp["Employee ID"] == employee_id for emp in st.session_state.employees)

        # Check duplicate Name combo
        name_exists = any(
            emp["First Name"].strip().lower() == first_name.strip().lower() and
            emp["Last Name"].strip().lower() == last_name.strip().lower()
            for emp in st.session_state.employees
        )

        if id_exists:
            error_msg = f"Employee ID '{employee_id}' already exists!"
        elif name_exists:
            error_msg = f"Employee '{first_name} {last_name}' already exists!"

    # If no errors → Add employee
    if error_msg == "":
        st.session_state.employees.append({
            "First Name": first_name,
            "Last Name": last_name,
            "Employee ID": employee_id
        })
        st.success(f"Added employee: {first_name} {last_name}")
    else:
        st.error(error_msg)

# --- Display Table ---
st.subheader("Employee Table")

if len(st.session_state.employees) == 0:
    st.info("No employees added yet.")
else:
    df = pd.DataFrame(st.session_state.employees)

    # Display table with delete buttons
    for i, row in df.iterrows():
        cols = st.columns([3, 3, 3, 1])
        cols[0].write(row["First Name"])
        cols[1].write(row["Last Name"])
        cols[2].write(row["Employee ID"])

        # Delete Button
        if cols[3].button("Delete", key=f"delete_{i}"):
            st.session_state.employees.pop(i)
            st.rerun()     # <--- FIXED HERE

    # --- CSV Download ---
    st.write("")  # spacing
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)

    st.download_button(
        label="Download CSV",
        data=csv_buffer.getvalue(),
        file_name="employees.csv",
        mime="text/csv"
    )

