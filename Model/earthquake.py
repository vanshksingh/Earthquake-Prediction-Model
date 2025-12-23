import streamlit as st
from ml import pred

st.title('Earthquake Prediction')
lat = st.number_input('Enter Latitude', -90.0, 90.0, 28.7041, 0.0001)
lon = st.number_input('Enter Longitude', -180.0, 180.0, 77.1025, 0.0001)

st.text(f'Predicted Magnitude: {pred(lat, lon)[0]:.2f}')
