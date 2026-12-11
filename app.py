import streamlit as st
st.title("wine_quality")
st.header("feature information about wine quality")
st.subheader("user information")
st.text("we are using stream for ml model")
name=st.text_input("Enter name")
st.write("name",name)
st.info("the text display")
st.success("good predictor")
st.warning("bad predictor")
st.metric("average",350)
st.metric("sum",350)
st.text_input("enter_name")
st.number_input("enter age")
st.slider("hours")
st.selectbox("gender",["male","female"])
st.radio("gender",["male","female"])
st.text_area("write the text")

tab1,tab2,tab3 = st.tabs(3)
with tab1:
    st.write("this is tab one")
with tab2:
    st.write("this is tab two")
with tab3:
    st.write("this is tab three")
