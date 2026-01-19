import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt

# Load model
# Assumption:
# Sensor readings are assumed to be accurate and represent normal operating conditions

@st.cache_resource
def load_model():
    with open('prediction_model.pkl', 'rb') as file:
        return pickle.load(file)

model = load_model()

# Title
st.title('🔧 Equipment Failure Prediction Dashboard')
st.write('Estimate likelihood of failure within next 7 days')

# Sidebar for inputs
st.sidebar.header('Equipment Readings')

temperature = st.sidebar.slider('Temperature (°F)', 50, 100, 75)
vibration = st.sidebar.slider('Vibration Level', 0.0, 3.0, 0.5)
hours_run = st.sidebar.number_input('Operating Hours', 0, 5000, 1500)
last_service = st.sidebar.number_input('Days Since Last Service', 0, 365, 30)

# Create dataframe from inputs
input_data = pd.DataFrame({
    'Temperature': [temperature],
    'Vibration': [vibration],
    'Hours_Run': [hours_run],
    'Last_Service_Days': [last_service]
})

# Make prediction
if st.sidebar.button('Predict'):
    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)[0][1] * 100
    
    # Display result
    st.header('Prediction Result')
    
    if prediction[0] == 1:
        st.error(f'⚠️ WARNING: High failure risk ({probability:.1f}%)')
        st.write('**Recommendation:** Schedule maintenance immediately')
    else:
        st.success(f'✓ Equipment is healthy ({probability:.1f}% failure risk)')
        st.write('**Recommendation:** Continue normal operations')
    
    # Show inputs
    st.subheader('Current Readings')
    st.dataframe(input_data)
    
    # Gauge chart
    fig, ax = plt.subplots(figsize=(8, 2))
    ax.barh(['Risk Level'], [probability], color='red' if probability > 50 else 'green')
    ax.set_xlim(0, 100)
    ax.set_xlabel('Failure Probability (%)')
    st.pyplot(fig)

# Instructions
st.sidebar.markdown('---')
st.sidebar.info('Adjust the sliders to input current equipment readings, then click Predict.')
