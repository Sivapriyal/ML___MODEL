import streamlit as st
import pandas as pd
import joblib
st.set_page_config(
    page_title="wine_quality",
    page_icon="@@$$@@"
)
#st.cache_resource
def load_model():
    return joblib.load("wine_quality_best_model1.pkl")
model=load_model()
st.title("WineQualityCheck")
st.text("UserInput")
with st.form("inputs"):
    col1,col2=st.columns(2)
    with col1:
        fixed=st.number_input("fixed acidity",max_value=15,min_value=3)
        volatile=st.number_input("volatile",max_value=2,min_value=0)
        chlorides=st.slider("chlorides",max_value=2)
        freesulphur=st.number_input("rae sulphur",max_value=2,min_value=0)
        ph=st.slider("ph value",max_value=2)
        suphates=st.slider("suphates",max_value=2)
    with col2:
        ciric=st.number_input("ciric acid",max_value=2,min_value=0)
        residual=st.number_input("residual sugar",max_value=2,min_value=0)
        sulphurdioxide=st.number_input("total suphur dioxide",max_value=2,min_value=0)
        density=st.slider("density",max_value=2)
        alcohol=st.number_input("alcohol",max_value=2,min_value=0)
    submit=st.form_submit_button("form submitted")
if submit:
    data=pd.DataFrame([{
        'fixed acidity':fixed, 'volatile acidity':volatile, 
        'citric acid':ciric, 'residual sugar':residual,
       'chlorides':chlorides, 'free sulfur dioxide':freesulphur, 
       'total sulfur dioxide':sulphurdioxide, 'density':density,
       'pH':ph, 'sulphates':suphates,
         'alcohol':alcohol
    }])
    prediction=model.predict(data)

    if prediction==1:
        st.success("good quality")
    else:
        st.warning("bad quality")