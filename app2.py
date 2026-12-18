import streamlit as st
from SearchAgent import Search_agent_result
import asyncio
st.set_page_config(page_title="SearchAgent",page_icon="")
st.title("SearcAgent")
promt=st.text_input("Enter the query")
if st.button('Search'):
    if promt.strip():
        with st.spinner('searching....'):
            response= asyncio.run(Search_agent_result(promt))
    st.success("here is ur search data")
    st.write(response)
else:
    st.warning("no search found")