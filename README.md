# 🌿 HidupSihat Malaysia — Customer Lifestyle Segmentation & Wellness Recommender

An interactive machine learning web application built with **Streamlit** and a **1×6 Kohonen Self-Organising Map (KSOM)** to segment gym and digital wellness members by their daily habits and recommend personalized HidupSihat Malaysia wellness programmes.

🔗 **Live Web App:** [Insert your live Streamlit link here]

---

## 📋 Overview
Traditional demographic grouping (age, gender, location) often fails to capture real customer needs. Using lifestyle data from **500 HidupSihat Malaysia members** across 8 features, this prototype uses an unsupervised **1×6 KSOM neural network** (`learning rate = 0.01`, `epochs = 1000`, `sigma = 1.0`) to classify members into **6 distinct lifestyle personas** and suggest tailored fitness, nutrition, or stress-recovery plans.

---

## ✨ Key Features
- **Interactive Lifestyle Input Form:** Enter customer details (`Age`, `BMI`, `Workout Frequency`, `Average Daily Steps`, `Monthly Spend`, `Stress Level`, `Sleep Hours`, and `Diet Quality`) via clean sliders and number inputs.
- **Automatic Z-Score Scaling:** Standardizes incoming inputs using the exact `StandardScaler` fitted during model training.
- **Real-Time KSOM Classification:** Maps the customer to their Best Matching Unit (BMU) on the 1×6 KSOM grid (`Cluster 0` to `Cluster 5`).
- **Actionable Wellness Recommendations:** Displays the customer's lifestyle persona, recommended programme, fit explanation, and key programme highlights.

---

## 🧩 Customer Segments (1×6 KSOM)

| Cluster | Lifestyle Persona | Recommended HidupSihat Programme |
| :--- | :--- | :--- |
| **Cluster 0** | Stressed, Sleep-Deprived Young Adults | Digital Stress & Sleep Recovery Pack |
| **Cluster 1** | High-Stress Active Walkers with Poor Nutrition | Executive Burnout & Meal-Prep Coaching |
| **Cluster 2** | Sedentary Older Lean Adults | Low-Impact Mobility & Longevity Programme |
| **Cluster 3** | Carefree Gym-Goers with Poor Diet | Sports Nutrition & Macro-Tracking Challenge |
| **Cluster 4** | Peak Wellness & High-Spend Enthusiasts | VIP Holistic Performance & Loyalty Tier |
| **Cluster 5** | Older High-BMI, Low-Stress Budget Users | Community Weight Management & Cardiometabolic Care |

---

## 📁 Repository Structure

```text
├── customer_lifestyle_model.py   # Main Streamlit web application
├── ksom_recommender.joblib       # Saved StandardScaler and trained 1x6 KSOM model
├── requirements.txt              # Python dependencies for deployment
└── README.md                     # Project documentation
