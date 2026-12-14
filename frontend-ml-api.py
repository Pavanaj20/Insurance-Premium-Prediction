import streamlit as st
import requests

API_URL = "http://13.201.225.223:8000/predict"

st.title('Insurance Premium Category Predictor')

st.markdown('Enter your details below:')

#Input Fields
Age = st.number_input("Age", min_value=1, max_value=100, value=40)
Height = st.number_input("Height (cm)", min_value=1, max_value=1000, value=189)
Weight = st.number_input("Weight (kg)", min_value=1, max_value=100, value=59)
Income_LPA = st.number_input("Annual Income (LPA)", min_value=1, value=10)
Smoker = st.selectbox("Are you a Smoker", ["Yes", "No"])
City = st.text_input("City", value = "Mumbai")
Occupation = st.selectbox("Occupation", ['Mechanical Engineer', 'Data Analyst', 'Doctor', 'Civil Engineer', 'Nurse', 'Pharmacist', 'HR Executive', 'Chartered Accountant', 'Marketing Manager', 'Shop Owner', 'Bank Officer', 'Accountant', 'Software Engineer', 'Sales Executive', 'Teacher'])

if st.button("Predict Premium Category"):
    input_data = {
        "Age": Age,
        "Height": Height,
        "Weight": Weight,
        "Income_LPA": Income_LPA,
        "Smoker": Smoker,
        "City": City,
        "Occupation": Occupation,
    }

    try:
        response = requests.post(API_URL, json=input_data)
        if response.status_code == 200:
            api_result = response.json()
            result = api_result['response']

            # Prediction Section
            st.success(f"Predicted Insurance Premium Category: **{result['predicted_category']}**")

            # Confidence Section
            st.markdown("### 📊 Prediction Confidence")
            confidence = result['confidence']
            col1, col2 = st.columns([1, 2])
            with col1:
                st.metric(
                    label="Model Confidence",
                    value=f"{confidence * 100:.1f}%"
                )
            with col2:
                st.progress(confidence)

            # Class Probability Section
            st.markdown("### 📈 Class Probabilities")
            probabilities = result['class_probabilities']
            for category, probability in probabilities.items():
                percentage = probability * 100
                st.write(f"**{category}**")
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.progress(probability)
                with col2:
                    st.write(f"**{percentage:.1f}%**")
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
        st.error(f"Could not connect to FastAPI server. Make sure it is running on port 8000.")
    except (KeyError, TypeError) as e:
        st.error(f"Unexpected API response structure: {e}")

