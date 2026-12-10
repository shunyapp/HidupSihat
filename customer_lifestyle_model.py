import streamlit as st
import joblib

# 1. Page Setup & Styling
st.set_page_config(
    page_title="HidupSihat Malaysia | Wellness Recommender",
    page_icon="🌿",
    layout="centered"
)

# 2. Load Trained 1x6 KSOM Model & Scaler
@st.cache_resource
def load_model():
    return joblib.load("ksom_recommender.joblib")

artifacts = load_model()
scaler = artifacts["scaler"]
som = artifacts["som"]

# 3. Cluster Personas, Explanations & Programme Mapping
# (Verify cluster order 0-5 matches your 1x6 KSOM Z-score heatmap)
PROGRAMMES = {
    0: {
        "persona": "Stressed, Sleep-Deprived Young Adults",
        "programme": "Digital Stress & Sleep Recovery Pack",
        "why": "Members in this group tend to be younger with high daily stress, shorter sleep duration, and a modest wellness budget.",
        "benefits": [
            "App-guided evening wind-down & sleep hygiene tracking",
            "10-minute daily breathwork & stress-reset audio sessions",
            "Affordable digital-first student/early-career subscription"
        ]
    },
    1: {
        "persona": "High-Stress Active Walkers with Poor Nutrition",
        "programme": "Executive Burnout & Meal-Prep Coaching",
        "why": "This segment stays active through daily walking but experiences high stress, fewer structured workouts, and lower diet quality.",
        "benefits": [
            "Weekly healthy meal-prep plans & 15-minute quick recipes",
            "Workplace stress-resilience & cortisol management coaching",
            "Short, high-efficiency 20-minute strength routines"
        ]
    },
    2: {
        "persona": "Sedentary Older Lean Adults",
        "programme": "Low-Impact Mobility & Longevity Programme",
        "why": "Older adults in this group already maintain a healthy BMI and good diet, so the main priority is increasing daily movement safely.",
        "benefits": [
            "Guided community walking clubs & gradual daily step goals",
            "Joint-friendly resistance training & flexibility classes",
            "Cardiovascular endurance & bone-health check-ins"
        ]
    },
    3: {
        "persona": "Carefree Gym-Goers with Poor Diet",
        "programme": "Sports Nutrition & Macro-Tracking Challenge",
        "why": "Younger, low-stress members who already work out regularly but need structured nutrition to match their fitness effort.",
        "benefits": [
            "1-on-1 dietitian macro & micronutrient review",
            "Practical healthy Malaysian food swap guide",
            "Partner discounts on balanced post-workout meals"
        ]
    },
    4: {
        "persona": "Peak Wellness & High-Spend Enthusiasts",
        "programme": "VIP Holistic Performance & Loyalty Tier",
        "why": "Highly engaged members with strong sleep, low stress, regular exercise, and higher willingness to invest in premium wellness.",
        "benefits": [
            "Smartwatch/wearable recovery & performance analytics",
            "Priority invites to weekend wellness retreats & workshops",
            "VIP loyalty perks and referral rewards"
        ]
    },
    5: {
        "persona": "Older High-BMI, Low-Stress Budget Users",
        "programme": "Community Weight Management & Cardiometabolic Care",
        "why": "Older, low-stress members who exercise actively but have higher BMI, shorter sleep, and prefer cost-effective programmes.",
        "benefits": [
            "Subsidized community group fitness & brisk-walking sessions",
            "Sustainable portion-control & weight-management coaching",
            "Evening sleep-routine optimization support"
        ]
    }
}

# 4. Header Section
st.title("🌿 HidupSihat Malaysia")
st.caption("KSOM Customer Segmentation & Personalized Wellness Programme Recommender")
st.markdown("Fill in the customer's lifestyle details below to classify them and generate a tailored wellness plan.")
st.divider()

# 5. Customer Input Form (2 Columns)
with st.form("customer_form"):
    st.subheader("📋 Customer Lifestyle Profile")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age (years)", min_value=18, max_value=85, step=1)
        bmi = st.number_input("BMI (kg/m²)", min_value=14.0, max_value=45.0, step=0.1)
        workout_freq = st.slider("Workout Frequency (days/week)", min_value=0,max_value=7)
        avg_steps = st.number_input("Average Daily Steps", min_value=500, max_value=25000, step=250)

    with col2:
        monthly_spend = st.number_input("Monthly Wellness Spend (RM)", min_value=0, max_value=2000, step=10)
        stress_level = st.slider("Stress Level (1 = Low, 10 = High)", min_value=1, max_value=10)
        sleep_hours = st.slider("Sleep Hours / Night", min_value=3, max_value=12, value=7)
        diet_quality = st.slider("Diet Quality (1 = Poor, 10 = Excellent)", min_value=1, max_value=10)

    submitted = st.form_submit_button("🔍 Evaluate Customer & Recommend Programme", use_container_width=True)

# 6. Prediction & Recommendation Output
if submitted:
    # Step 1: Format and standardize inputs using the training StandardScaler
    raw_input = [[age, bmi, workout_freq, avg_steps, monthly_spend, stress_level, sleep_hours, diet_quality]]
    scaled_input = scaler.transform(raw_input)

    # Step 2: Find the Best Matching Unit (BMU) on the 1x6 KSOM grid (column index = cluster 0-5)
    _, cluster_id = som.winner(scaled_input[0])
    cluster_id = int(cluster_id)
    result = PROGRAMMES[cluster_id]

    st.divider()
    st.subheader("🎯 Customer Evaluation & Recommendation")

    # Top Summary Cards
    c1, c2 = st.columns([1, 2])
    with c1:
        st.metric(label="Predicted Segment", value=f"Cluster {cluster_id}")
        st.caption(f"KSOM Winning Node: (0, {cluster_id})")
    with c2:
        st.info(f"**Persona:** {result['persona']}")

    # Detailed Programme Explanation
    st.success(f"### 🏆 Recommended Programme: {result['programme']}")
    st.markdown(f"**Why this fits:** {result['why']}")
    st.markdown("**Included Programme Highlights:**")
    for item in result["benefits"]:
        st.markdown(f"- {item}")