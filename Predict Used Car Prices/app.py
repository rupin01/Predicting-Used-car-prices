import streamlit as st

# Page setup
st.set_page_config(page_title="Car Price Predictor", page_icon="🚗", layout="centered")
st.title("🚗 Used Car Price Predictor")

# Simple prediction function
def predict_price(brand, year, kms, fuel, transmission, owners, condition):
    base_price = 500000  # 5 lakh base
    
    # Brand factors
    brand_factors = {
        "Maruti": 1.0, "Hyundai": 1.1, "Honda": 1.2, 
        "Tata": 0.9, "Toyota": 1.3, "Mahindra": 1.0
    }
    
    # Calculate price
    price = base_price * brand_factors.get(brand, 1.0)
    
    # Age depreciation (5% per year)
    age = 2023 - year
    price *= max(0.4, 1 - (age * 0.05))
    
    # Mileage depreciation
    price *= max(0.5, 1 - (kms / 200000))
    
    # Transmission premium
    if transmission == "Automatic":
        price *= 1.15
    
    # Owner discount
    owner_discount = {1: 1.0, 2: 0.9, 3: 0.8}
    price *= owner_discount.get(owners, 1.0)
    
    # Condition factor
    price *= (condition / 10)
    
    return round(price, -3)  # Round to nearest thousand

# Input form
st.write("### Enter Car Details")

brand = st.selectbox("Brand", ["Maruti", "Hyundai", "Honda", "Tata", "Toyota", "Mahindra"])
year = st.slider("Year", 2000, 2023, 2018)
kms = st.slider("Kilometers", 0, 200000, 50000)
fuel = st.radio("Fuel Type", ["Petrol", "Diesel", "CNG"])
transmission = st.radio("Transmission", ["Manual", "Automatic"])
owners = st.selectbox("Number of Owners", [1, 2, 3])
condition = st.slider("Condition (1-10)", 1, 10, 7)

# Predict button
if st.button("Predict Price", type="primary"):
    price = predict_price(brand, year, kms, fuel, transmission, owners, condition)
    st.success(f"### Estimated Price: ₹{price:,}")
    
    # Show details
    st.info(f"""
    **Details:**
    - {brand} car ({year})
    - {kms:,} km driven
    - {fuel} • {transmission}
    - {owners} owner{'s' if owners > 1 else ''}
    - Condition: {condition}/10
    """)

# Footer
st.markdown("---")
st.caption("Note: This is an estimate. Actual price may vary.")