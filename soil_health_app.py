import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib
from sklearn.preprocessing import StandardScaler

# Set Page Configuration
st.set_page_config(page_title="Soil Health Analyzer", page_icon="🌱", layout="centered")

# Title & Header
st.title("🌱 Soil Health Assessment Tool")
st.header("Comprehensive Soil Quality Evaluation")
st.subheader("Predict and analyze your soil's health status")
st.write("This app helps farmers and agronomists assess soil health using machine learning models.")

# Load pre-trained model (replace with your actual model)
try:
    model = joblib.load('soil_health_model.pkl')
    st.success("✅ Model loaded successfully!")
except:
    st.warning("⚠️ Model file not found. Using demo mode with sample predictions.")

# Sidebar for user inputs
with st.sidebar:
    st.header("🔧 Soil Parameters")
    st.write("Enter your soil test results:")

    # Soil parameter inputs
    ph = st.slider("pH Level", 3.0, 10.0, 6.5, 0.1)
    organic_matter = st.slider("Organic Matter (%)", 0.1, 10.0, 2.5, 0.1)
    nitrogen = st.slider("Nitrogen (ppm)", 0, 200, 50)
    phosphorus = st.slider("Phosphorus (ppm)", 0, 150, 30)
    potassium = st.slider("Potassium (ppm)", 0, 300, 100)
    moisture = st.slider("Moisture Content (%)", 5, 50, 20)
    bulk_density = st.slider("Bulk Density (g/cm³)", 1.0, 2.0, 1.4, 0.1)

# Create feature dictionary
soil_data = {
    'pH': ph,
    'Organic_Matter': organic_matter,
    'Nitrogen': nitrogen,
    'Phosphorus': phosphorus,
    'Potassium': potassium,
    'Moisture': moisture,
    'Bulk_Density': bulk_density
}

# Convert to DataFrame
df_soil = pd.DataFrame([soil_data])

# Display input data
st.subheader("📋 Your Soil Parameters")
st.dataframe(df_soil.style.highlight_max(axis=0, color='#90EE90'))

# Prediction section
if st.button("🔍 Analyze Soil Health"):
    with st.spinner('Analyzing soil parameters...'):
        try:
            # Preprocess (same as training)
            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(df_soil)

            # Predict
            health_score = model.predict(scaled_data)[0]

            # Interpret score
            if health_score < 30:
                health_status = "Poor ❌"
                recommendation = "Urgent improvement needed. Consider organic amendments and balanced fertilization."
            elif health_score < 60:
                health_status = "Moderate ⚠️"
                recommendation = "Needs improvement. Targeted nutrient management recommended."
            else:
                health_status = "Good ✅"
                recommendation = "Maintain current practices. Regular monitoring advised."

            # Display results
            st.subheader("📊 Soil Health Report")
            col1, col2 = st.columns(2)
            col1.metric("Health Score", f"{health_score:.1f}/100")
            col2.metric("Health Status", health_status)

            st.progress(int(health_score))

            st.subheader("📝 Recommendations")
            st.info(recommendation)

            # Nutrient balance analysis
            st.subheader("⚖️ Nutrient Balance")
            npk_ratio = (nitrogen + phosphorus) / (potassium + 1e-6)
            st.write(f"NPK Ratio: {npk_ratio:.2f}")

            if npk_ratio < 0.8:
                st.warning("Low N-P relative to K - consider nitrogen-phosphorus fertilizers")
            elif npk_ratio > 1.2:
                st.warning("High N-P relative to K - consider potassium supplements")
            else:
                st.success("Balanced N-P-K ratio detected")

        except:
            # Demo mode fallback
            health_score = np.clip(
                (ph*5) + (organic_matter*4) + (nitrogen*0.2) + (phosphorus*0.3) + (potassium*0.1) - (bulk_density*20),
                0, 100
            )
            st.warning("⚠️ Using demo calculations (install model for accurate predictions)")
            st.metric("Estimated Health Score (Demo)", f"{health_score:.1f}/100")

# Visualization section
st.subheader("📈 Soil Parameter Visualization")
fig, ax = plt.subplots(figsize=(10, 6))
nutrients = ['Nitrogen', 'Phosphorus', 'Potassium']
values = [nitrogen, phosphorus, potassium]
ax.bar(nutrients, values, color=['#4CAF50', '#2196F3', '#FFC107'])
ax.set_title('Primary Nutrient Levels')
ax.set_ylabel('ppm')
st.pyplot(fig)

# Soil health info expander
with st.expander("💡 Soil Health Information"):
    st.markdown("""
    **What makes soil healthy?**
    - Optimal pH (6.0-7.5 for most crops)
    - 3-5% Organic Matter
    - Balanced N-P-K nutrients
    - Good soil structure
    - Proper moisture retention

    **Why it matters:**
    - Increases crop yields
    - Reduces fertilizer needs
    - Improves water retention
    - Supports soil microorganisms
    """)

# Sample data download
st.subheader("📥 Sample Data")
st.download_button(
    label="Download Sample Soil Test CSV",
    data=pd.DataFrame({
        'Parameter': ['pH', 'Organic_Matter', 'Nitrogen', 'Phosphorus', 'Potassium'],
        'Optimal_Range': ['6.0-7.5', '3-5%', '40-60 ppm', '30-50 ppm', '150-250 ppm']
    }).to_csv(index=False),
    file_name='soil_test_template.csv',
    mime='text/csv'
)

# Footer
st.markdown("---")
st.markdown("🌍 Made for sustainable agriculture | [Learn about soil health](https://www.nrcs.usda.gov/conservation-basics/natural-resource-concerns/soils/soil-health)")
