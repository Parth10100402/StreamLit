
import streamlit as st
import pandas as pd
import random
import plotly.express as px
from datetime import date, timedelta

st.set_page_config(
    page_title="People Insights",
    page_icon="👥",
    layout="wide"
)

# Generate fixed fictional dataset
@st.cache_data
def create_dataset():

    random.seed(42)

    first_names = [
        "Aarav", "Vivaan", "Aditya", "Arjun", "Reyansh",
        "Ishaan", "Kabir", "Rohan", "Rahul", "Karan",
        "Ananya", "Aarohi", "Diya", "Isha", "Priya",
        "Sneha", "Meera", "Aditi", "Kavya", "Riya",
        "Saanvi", "Nisha", "Pooja", "Neha", "Simran"
    ]

    last_names = [
        "Sharma", "Verma", "Gupta", "Singh", "Kumar",
        "Patel", "Mehta", "Agarwal", "Joshi", "Malhotra",
        "Shah", "Mishra", "Reddy", "Das", "Chopra"
    ]

    cities = [
        "Delhi", "Mumbai", "Bangalore", "Hyderabad",
        "Pune", "Noida", "Ghaziabad", "Chennai",
        "Kolkata", "Jaipur", "Lucknow", "Ahmedabad"
    ]

    departments = [
        "IT", "HR", "Finance", "Marketing",
        "Sales", "Operations"
    ]

    education = [
        "B.Tech", "BBA", "MBA", "BCA",
        "MCA", "B.Com", "M.Tech", "BA", "M.Sc"
    ]

    genders = ["Male", "Female", "Other"]

    records = []
    start_date = date(2018, 1, 1)

    for i in range(1, 1001):

        first = random.choice(first_names)
        last = random.choice(last_names)

        name = first + " " + last
        department = random.choice(departments)

        age = random.randint(21, 58)
        experience = random.randint(0, min(age - 20, 30))

        salary = random.randint(25000, 150000)

        joining_date = start_date + timedelta(
            days=random.randint(0, 3200)
        )

        records.append({
            "Employee_ID": f"EMP{i:04d}",
            "Name": name,
            "Age": age,
            "Gender": random.choice(genders),
            "City": random.choice(cities),
            "Department": department,
            "Education": random.choice(education),
            "Experience": experience,
            "Salary": salary,
            "Joining_Date": joining_date,
            "Performance_Rating": random.randint(1, 5),
            "Employment_Status": random.choice(
                ["Active", "Active", "Active", "On Leave", "Inactive"]
            ),
            "Email": f"{first.lower()}.{last.lower()}{i}@example.com"
        })

    return pd.DataFrame(records)


df = create_dataset()

# Sidebar
st.sidebar.title("👥 People Insights")
st.sidebar.write("Population Analytics System")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Employee Records", "Employee Profile", "Data Analysis"]
)

st.sidebar.divider()
st.sidebar.caption("Dataset: 1000 fictional records")

# Dashboard
if page == "Dashboard":

    st.title("👥 People Insights Dashboard")
    st.write("Employee and population data analytics")

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total People", f"{len(df):,}")
    col2.metric("Average Age", f"{df['Age'].mean():.1f} years")
    col3.metric("Average Salary", f"₹{df['Salary'].mean():,.0f}")
    col4.metric(
        "Active Employees",
        int((df["Employment_Status"] == "Active").sum())
    )

    st.subheader("Department Distribution")

    department_data = df["Department"].value_counts().reset_index()
    department_data.columns = ["Department", "Employees"]

    fig1 = px.pie(
        department_data,
        names="Department",
        values="Employees",
        hole=0.4,
        title="Employees by Department"
    )

    st.plotly_chart(fig1, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Employees by City")

        city_data = df["City"].value_counts().reset_index()
        city_data.columns = ["City", "Employees"]

        fig2 = px.bar(
            city_data,
            x="City",
            y="Employees",
            color="Employees"
        )

        st.plotly_chart(fig2, use_container_width=True)

    with col2:
        st.subheader("Salary Distribution")

        fig3 = px.histogram(
            df,
            x="Salary",
            nbins=20,
            title="Salary Distribution"
        )

        st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Gender Distribution")

    gender_data = df["Gender"].value_counts().reset_index()
    gender_data.columns = ["Gender", "Count"]

    fig4 = px.bar(
        gender_data,
        x="Gender",
        y="Count",
        color="Gender"
    )

    st.plotly_chart(fig4, use_container_width=True)


# Employee Records
elif page == "Employee Records":

    st.title("📋 Employee Records")

    st.write("Search and filter all 1000 employee records.")

    search = st.text_input("Search by Name or Employee ID")

    col1, col2, col3 = st.columns(3)

    with col1:
        city_filter = st.multiselect(
            "Select City",
            sorted(df["City"].unique())
        )

    with col2:
        department_filter = st.multiselect(
            "Select Department",
            sorted(df["Department"].unique())
        )

    with col3:
        gender_filter = st.multiselect(
            "Select Gender",
            sorted(df["Gender"].unique())
        )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(
                search, case=False
            ) |
            filtered_df["Employee_ID"].str.contains(
                search, case=False
            )
        ]

    if city_filter:
        filtered_df = filtered_df[
            filtered_df["City"].isin(city_filter)
        ]

    if department_filter:
        filtered_df = filtered_df[
            filtered_df["Department"].isin(department_filter)
        ]

    if gender_filter:
        filtered_df = filtered_df[
            filtered_df["Gender"].isin(gender_filter)
        ]

    st.metric("Matching Records", len(filtered_df))

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Filtered CSV",
        data=csv,
        file_name="employee_records.csv",
        mime="text/csv"
    )


# Employee Profile
elif page == "Employee Profile":

    st.title("🔍 Employee Profile")

    employee_id = st.selectbox(
        "Select Employee ID",
        df["Employee_ID"].tolist()
    )

    employee = df[df["Employee_ID"] == employee_id].iloc[0]

    st.subheader(employee["Name"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Age", employee["Age"])
    col2.metric("Experience", f"{employee['Experience']} years")
    col3.metric("Salary", f"₹{employee['Salary']:,}")

    st.divider()

    st.write("**Employee ID:**", employee["Employee_ID"])
    st.write("**Gender:**", employee["Gender"])
    st.write("**City:**", employee["City"])
    st.write("**Department:**", employee["Department"])
    st.write("**Education:**", employee["Education"])
    st.write("**Joining Date:**", employee["Joining_Date"])
    st.write("**Performance Rating:**", employee["Performance_Rating"], "/5")
    st.write("**Employment Status:**", employee["Employment_Status"])
    st.write("**Email:**", employee["Email"])


# Data Analysis
elif page == "Data Analysis":

    st.title("📊 Advanced Data Analysis")

    st.subheader("Department-wise Salary Analysis")

    salary_data = df.groupby(
        "Department"
    )["Salary"].mean().reset_index()

    fig = px.bar(
        salary_data,
        x="Department",
        y="Salary",
        color="Department",
        title="Average Salary by Department"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Age vs Salary Relationship")

    fig2 = px.scatter(
        df,
        x="Age",
        y="Salary",
        color="Department",
        hover_data=["Name", "City"],
        title="Age and Salary Comparison"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Statistical Summary")

    st.dataframe(
        df[["Age", "Experience", "Salary", "Performance_Rating"]]
        .describe(),
        use_container_width=True
    )

    st.subheader("Education Distribution")

    education_data = df["Education"].value_counts().reset_index()
    education_data.columns = ["Education", "Count"]

    fig3 = px.pie(
        education_data,
        names="Education",
        values="Count",
        title="Education Background"
    )

    st.plotly_chart(fig3, use_container_width=True)


st.divider()

st.caption(
    "People Insights | Python + Streamlit + Pandas + Plotly | Academic Demo"
)
