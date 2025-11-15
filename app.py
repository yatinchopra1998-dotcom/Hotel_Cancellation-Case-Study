import streamlit as st

st.title('Calculate Your BMI')

# Inputs
wt = st.text_input('Enter Your Weight in Kgs:')
h = st.text_input('Enter Your Height in cms:')

if wt and h:   # Run BMI only when both fields have input
    try:
        wt = float(wt)
        h = float(h) / 100  # convert cm to meters
        
        bmi = wt / (h ** 2)

        st.success(f'Your BMI is: {bmi:.2f}')
        
        # Optional: classify BMI
        if bmi < 18.5:
            st.warning("You're underweight.")
        elif 18.5 <= bmi < 24.9:
            st.info("You are in the normal range.")
        elif 25 <= bmi < 29.9:
            st.warning("You are overweight.")
        else:
            st.error("You are in the obese range.")

    except:
        st.error("Please enter valid numeric values.")
