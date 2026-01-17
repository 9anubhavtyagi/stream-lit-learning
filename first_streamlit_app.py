import streamlit as st

# Title
st.title("My First Streamlit App")

# Text
st.write("Hello World")

# Header
st.header("Header")

# Subheader
st.write("Subheader")


# Checkbox
if st.checkbox("Show/Hide"):
    st.text("Showing the widget")


# Radio Button
gender = st.radio("Select Gender", ('Male', 'Female'))
st.write(gender)

btn = st.button("Click me")
if btn:
    st.text("Clicked")

# Take a number and show its square
num = st.number_input("Enter a number")
square_btn = st.button("Calculate Square")

if square_btn:
    result = num**2
    st.subheader(result)


# Selection widgets
hobby = st.selectbox("Select your hobby", ["Coding", "Reading", "Gaming", "Writing"])
st.text(f"My favorite hobby is {hobby}")


# Multi-Selection widgets
hobbies = st.multiselect("Select your hobby", ["Coding", "Reading", "Gaming", "Writing"])
st.text(f"My hobbies are {hobbies}")


# Status Messages (Color-coded alerts)
st.success("Task completed successfully!")
st.info("This is an information message.")
st.warning("This is a warning.")
st.error("Something went wrong!")


# Slider (Good for ranges or specific values)
level = st.slider("Select your skill level:", 1, 100, 50)
st.write(f"Value selected: {level}")

# Text Input (Passwords & Text Areas)
username = st.text_input("Enter username:", type="default")
password = st.text_input("Enter password:", type="password")
feedback = st.text_area("Write a long review:")

st.success(username)
st.warning(password)
st.info(feedback)


# 6. Sidebar (Organizing your layout)
st.sidebar.title("App Settings")
st.sidebar.button("Refresh Cache")

# Image
st.image("yes_img.jpg")



