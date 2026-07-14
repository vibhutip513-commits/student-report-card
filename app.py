import streamlit as st

# Set page title and layout
st.set_page_config(page_title="Student Report Card Generator", page_icon="📝")

st.title("📝 Student Report Card Generator")
st.write("Fill in the student details below to generate a detailed report card.")

# 1. Enter student name
name = st.text_input("Enter Student Name:", placeholder="e.g. John Doe")

st.subheader("Enter Marks for 5 Subjects (0-100)")

# Using a nice columns layout for entering marks cleanly
col1, col2, col3, col4, col5 = st.columns(5)
cols = [col1, col2, col3, col4, col5]

marks = []
for i in range(5):
    with cols[i]:
        # number_input restricts input to valid ranges and formats automatically
        mark = st.number_input(f"Subject {i+1}", min_value=0, max_value=100, value=0, step=1, key=f"sub_{i}")
        marks.append(mark)

# Trigger calculations only if a name is provided
if name:
    st.markdown("---")
    st.header(f"📊 Report Card: {name}")
    
    # 2. Basic Math Calculations
    total_marks = sum(marks)
    avg_marks = total_marks / len(marks)
    highest = max(marks)
    lowest = min(marks)
    
    # Display metrics side-by-side
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    m_col1.metric("Total Marks", f"{total_marks} / 500")
    m_col2.metric("Average Marks", f"{avg_marks:.2f}%")
    m_col3.metric("Highest Mark", highest)
    m_col4.metric("Lowest Mark", lowest)
    
    # 3. Pass / Fail Logic
    pass_count = 0
    fail_count = 0
    for mark in marks:
        if mark >= 33:
            pass_count += 1
        else:
            fail_count += 1
            
    st.markdown("---")
    
    # Overall Result Display with color highlights
    if pass_count >= 3:
        st.success(f"🏆 **Overall Result: PASS** (Passed in {pass_count} subjects, Failed in {fail_count})")
    else:
        st.error(f"❌ **Overall Result: FAIL** (Passed in {pass_count} subjects, Failed in {fail_count})")
        
    # 4. Grading System Table
    st.subheader("📚 Subject-wise Breakdown")
    
    # Preparing data to show in a beautiful interactive table
    table_data = []
    
    for idx, mark in enumerate(marks, 1):
        if mark >= 90 and mark <= 100:
            grade = "A+"
        elif mark >= 80 and mark < 90:
            grade = "A"
        elif mark >= 70 and mark < 80:
            grade = "B+"
        elif mark >= 60 and mark < 70:
            grade = "B"
        elif mark >= 50 and mark < 60:
            grade = "C+"
        elif mark >= 40 and mark < 50:
            grade = "C"
        elif mark >= 33 and mark < 40:
            grade = "D"
        else:
            grade = "F (Fail)"
            
        status = "Pass" if mark >= 33 else "Fail"
        
        table_data.append({
            "Subject": f"Subject {idx}",
            "Marks Obtained": mark,
            "Grade": grade,
            "Status": status
        })
        
    # Render the data elegantly inside Streamlit's native data table
    st.dataframe(table_data, use_container_width=True)
else:
    st.info("💡 Please type the student's name above to view the generated report card.")