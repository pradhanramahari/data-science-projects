# import streamlit
import streamlit as st
#2. add a title to your app
st.title("my first streamlit app created by hari")

#3. add some text
st.write("welcome! this app calculates the square of a number.")

#4.create an interactive slider
st.header("select a Number")
number = st.slider("Pick a number", min_value=0, max_value=100, value=5) # defult value 5

#5. Calculate and display the result
st.subheader("Result")
squared_number = number * number
st.write(f"the square of **{number}** is **{squared_number}**.")
