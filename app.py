#Streamlit Dashboard 

import streamlit as st #Create web Dashboard
import joblib #Load saved ML Model
import pandas as pd #Import for the data handling 


# Custom Dashboard styling
# =========================================================
# CUSTOM DASHBOARD STYLING
# =========================================================

st.markdown("""
<style>

/* ===== MAIN BACKGROUND ===== */

.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(37,99,235,0.18), transparent 25%),
        radial-gradient(circle at 90% 20%, rgba(124,58,237,0.15), transparent 25%),
        linear-gradient(135deg, #050b18 0%, #0b1224 50%, #111827 100%);
    color: #ffffff;
}

/* ===== COMPACT SIDEBAR ===== */

[data-testid="stSidebar"] {
    background-color: white;
}

[data-testid="stSidebar"] * {
    color: black !important;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1rem;
    padding-bottom: 0.5rem;
}

[data-testid="stSidebar"] h2 {
    font-size: 20px !important;
    margin-bottom: 5px !important;
}

[data-testid="stSidebar"] h3 {
    font-size: 15px !important;
    margin-top: 8px !important;
    margin-bottom: 3px !important;
}

[data-testid="stSidebar"] p {
    font-size: 12px !important;
    line-height: 1.25 !important;
    margin-bottom: 3px !important;
}

[data-testid="stSidebar"] hr {
    margin: 7px 0 !important;
    border-color: #d1d5db;
}


/* ===== MAIN CONTENT ===== */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}


/* ===== HEADINGS ===== */

h1 {
    color: #ffffff !important;
    font-weight: 800 !important;
    letter-spacing: 1px;
}

h2 {
    color: #e2e8f0 !important;
    font-weight: 750 !important;
}

h3 {
    color: #cbd5e1 !important;
    font-weight: 700 !important;
}


/* ===== NORMAL TEXT ===== */

p {
    color: #cbd5e1 !important;
}


/* ===== METRIC CARDS ===== */

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(30,41,59,0.95),
        rgba(15,23,42,0.95)
    );

    border: 1px solid rgba(96,165,250,0.25);
    border-radius: 18px;

    padding: 20px;

    box-shadow:
        0 8px 25px rgba(0,0,0,0.35),
        inset 0 1px 0 rgba(255,255,255,0.05);

    transition: 0.3s;
}


/* ===== METRIC HOVER ===== */

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);

    border: 1px solid rgba(59,130,246,0.7);

    box-shadow:
        0 12px 35px rgba(37,99,235,0.25);
}


/* ===== METRIC LABEL ===== */

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-weight: 600 !important;
}


/* ===== METRIC VALUE ===== */

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: 800 !important;
}


/* ===== BUTTON ===== */

.stButton > button {
    width: 100%;

    background: linear-gradient(
        90deg,
        #2563eb,
        #4f46e5,
        #7c3aed
    );

    color: white !important;

    border: none;
    border-radius: 14px;

    padding: 13px 20px;

    font-size: 16px;
    font-weight: 700;

    box-shadow:
        0 8px 20px rgba(37,99,235,0.30);

    transition: all 0.25s ease;
}


/* ===== BUTTON HOVER ===== */

.stButton > button:hover {
    transform: translateY(-2px) scale(1.01);

    box-shadow:
        0 12px 30px rgba(79,70,229,0.45);
}


/* ===== DOWNLOAD BUTTON ===== */

.stDownloadButton > button {
    width: 100%;

    background: linear-gradient(
        90deg,
        #059669,
        #10b981
    );

    color: white !important;

    border: none;
    border-radius: 14px;

    padding: 12px;

    font-weight: 700;
}


/* ===== INPUT BOXES ===== */

div[data-baseweb="input"],
div[data-baseweb="select"] {
    border-radius: 10px;
}


/* ===== SELECT BOX ===== */

div[data-baseweb="select"] > div {
    background-color: #111827;
    border: 1px solid #334155;
}


/* ===== NUMBER INPUT ===== */

input {
    color: white !important;
}


/* ===== SLIDER ===== */

[data-testid="stSlider"] {
    padding-top: 10px;
}


/* ===== PROGRESS BAR ===== */

[data-testid="stProgress"] {
    background-color: #1e293b;
    border-radius: 12px;
    height: 14px;
}


/* ===== INFO / SUCCESS / WARNING / ERROR ===== */

div[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.10);
}


/* ===== DIVIDER ===== */

hr {
    border: none;
    height: 1px;

    background: linear-gradient(
        90deg,
        transparent,
        #475569,
        transparent
    );

    margin: 30px 0;
}


/* ===== DATAFRAME ===== */

[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
}


/* ===== CHART CONTAINER ===== */

[data-testid="stVegaLiteChart"] {
    background: rgba(15,23,42,0.65);
    border-radius: 16px;
    padding: 10px;
    border: 1px solid rgba(96,165,250,0.15);
}


/* ===== FOOTER ===== */

.footer {
    text-align: center;

    color: #64748b;

    margin-top: 40px;

    padding: 20px;

    border-top: 1px solid #1e293b;
}

.footer span {
    color: #60a5fa;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


#===========================================================#

# =========================================================
# SIDEBAR - PROJECT INFORMATION
# =========================================================

with st.sidebar:

    st.markdown("## 🏦 NextGen Bank AI")

    st.markdown("---")

    # Project Info
    st.markdown("### 📌 Project Info")

    st.write(
        "NextGen Bank AI is an AI-powered fraud detection "
        "system designed to identify potentially fraudulent "
        "banking transactions."
    )

    st.markdown("---")

    # Model Details
    st.markdown("### 🤖 Model Details")

    st.write("**Model:** Logistic Regression")
    st.write("**Accuracy:** 99.1%")
    st.write("**Task:** Fraud Detection")
    st.write("**Dataset:** Credit Card Transactions")

    st.markdown("---")

    # Features
    st.markdown("### 🔍 Key Features")

    st.write("• Fraud Risk Prediction")
    st.write("• AI Risk Meter")
    st.write("• Transaction Analytics")
    st.write("• Fraud Rate Analysis")
    st.write("• Transaction Report")

    st.markdown("---")

    # Developer
    st.markdown("### 👨‍💻 Developed By")

    st.markdown("**Saurabh Gaikwad**")

    st.caption("Data Analyst | AI & ML Project")

    #=============================================#


#load Dataset

df = pd.read_csv("dataset/creditcard.csv")




#load Trained Model 
model = joblib.load("Fraud_detection_model.pk1")

#App Title
st.title("🏛️ NextGen Bank AI")
st.subheader("Fraud Detection System")

st.write("Enter transaction details to check fraud risk.")
amount = st.number_input(
    "Enter Transaction Amount (₹)",
    min_value=0.0
)

#Transaction_hour Input
transaction_hour = st.slider(
    "Transaction Hour",
    0,
    23
)

#Merchant_category Input

merchant_Category = st.selectbox(
    "Select Merchant Category",
    [
        "Shopping",
        "Food",
        "Travel",
        "Electronics",
        "Others"
    ]
)

#Foreign Transaction Input
 
foreign_transaction = st.selectbox(
    "Is it a Foreign Transaction?",
    ["No", "Yes"]
)

#Location_mismatch Input

location_mismatch = st.selectbox(
    "Is there a Location Mismatch ?",
    ["No","Yes"]
)

#Device Trust Score Input

device_trust_score = st.slider(
    "Device Trust Score",
    0,
    100,
    50
)

#Velocity Last 24 Hours Input 

velocity_last_24h = st.number_input(
    "Number of Transaction In Last 24 Hours",
    min_value=0,
    value=1
)

#Cardholder Age Input

cardholder_age = st.number_input(
    "Enter Cardholder Age",
    min_value=18,
    max_value=100,
    value=25
)

# Predict Fraud Button

if st.button("🔍 Predict Fraud"):
    st.write("Checking Transaction ...")

    # Convert Merchant Category into Number
    merchant_map = {
        "Shopping": 0,
        "Food": 1,
        "Travel": 2,
        "Electronics": 3,
        "Others": 4
    }

    # Prepare Input Data
    input_data = pd.DataFrame([[
        0,
        amount,
        transaction_hour,
        merchant_map[merchant_Category],
        1 if foreign_transaction == "Yes" else 0,
        1 if location_mismatch == "Yes" else 0,
        device_trust_score,
        velocity_last_24h,
        cardholder_age
    ]], columns=[
        "transaction_id",
        "amount",
        "transaction_hour",
        "merchant_category",
        "foreign_transaction",
        "location_mismatch",
        "device_trust_score",
        "velocity_last_24h",
        "cardholder_age"
    ])

    # Predict using trained model
    prediction = model.predict(input_data)

    #Calculate Fraud Probability
    import numpy as np
    score = model.decision_function(input_data)[0]
    fraud_probability = (1/(1+ np.exp(-score))) * 100

    #Dashboard Matric Cards

    col1,  col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Transaction Amount",
            f"₹{amount:.2f}"
        )

    with col2:
        st.metric(
            "🛡️ Fraud Risk",
            f"{fraud_probability:.2f}%"
        )

    with col3:
        st.metric (
            "📱 Device Trust",
            f"{device_trust_score}/100"
        )


    #Display Fraud Risk
    st.write(f"### Fraud Risk:  {fraud_probability: .2f}%")

    #Risk Level 
    if fraud_probability < 30 :
        st.success("🟢 Low Risk")
    elif fraud_probability < 70 :
        st.warning("🟡 Medium Risk")
    else:
        st.error("🔴 High Risk")

    # Visual Risk Meter
    st.subheader("🎯 AI Risk Meter")

    risk_value = min(max(fraud_probability / 100, 0.0), 1.0)
    st.progress(risk_value)

    # AI Decision
    st.subheader("👾 AI decision")

    if fraud_probability < 70:
        st.success("✅ Transaction Approved")
        st.write("AI model has classified this transaction as safe.")
    else:
        st.error("🚨 Transaction Blocked")
        st.write("AI model has detected a high fraud risk.")


    #Risk Interpretation

    st.subheader("📊 Risk Interpretation")

    if fraud_probability < 30 :
        st.write("🟢 **Low Risk** Transaction appears to be safe.")
    elif fraud_probability < 70 :
        st.write("🟡 **Medium Risk** Transaction requires additional attention.")
    else:
        st.write("🔴 **High Risk** Transaction should be reviewed for possible fraud.")

    #Risk Visualization

    st.subheader("📊 Risk Visualization")

    risk_chart_data = pd.DataFrame({
        "Risk":["Current Transaction"],
        "Fraud Probability": [fraud_probability]
    })    

    st.bar_chart(
        risk_chart_data,
        x="Risk",
        y="Fraud Probability"
    )

    #Overall Fraud Analytics 

    st.subheader("📈 Overall Fraud Analytics")

    #Calculation Transaction Statistics
    total_transactions = len (df)

    fraud_transactions = df["is_fraud"].sum()

    genuine_transactions = total_transactions - fraud_transactions
    fraud_rate = (fraud_transactions/ total_transactions)*100

    #Display analytics cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "📊 Total Transactions",
            f"{total_transactions:,}"
        )

    with col2:
        st.metric(
            "🚨 Fraud Transactions",
            f"{fraud_transactions:,}"
        )

    with col3:
        st.metric(
            "✅ Genuine Transactions",
            f"{genuine_transactions:,}"
        )

    with col4:
        st.metric(
            "🎢 Fraud Rate",
            f"{fraud_rate:.2f}%"
        )

    #Merchant Category Fraud Analysis

    st.subheader("🏪 Fraud by Merchant Category")

    merchant_fraud = df.groupby("merchant_category")["is_fraud"].sum()

    st.bar_chart(merchant_fraud)

    # Overall Transactions Distribution

    st.subheader("📊 Genuine Vs Fraud Transactions")
    transaction_distribution = pd.DataFrame({
        "Transaction Type": ["Genuine","Fraud"],
        "Count": [
            genuine_transactions,
            fraud_transactions
        ]
    })

    st.bar_chart(
        transaction_distribution,
        x="Transaction Type",
        y="Count"
    )


    # Fraud Rate Visualization

    st.subheader("📉 Overall Fraud Rate")
    fraud_transactions = int(df["is_fraud"].sum())
    total_transactions = len(df)

    fraud_rate = (fraud_transactions/ total_transactions)*100
    st.progress(min(fraud_rate/100, 1.0))

    st.write(f"🚨 Fraud Rate: {fraud_rate:2f}%")

    if fraud_rate < 5:
        st.success("🟢 Fraud rate is relatively low in the database.")
    elif fraud_rate < 20:
        st.warning("🟡 Fraud rate requires monitoring.")
    else:
        st.error("🔴 High Fraud rate detect in the dataset.")
    

    # AI Model Performance
    st.subheader("👾 AI Model Perfomance")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🎯 Model Accuracy",
            "99.1%"
        )

    with col2:
        st.metric(
            "🧠 Model Type",
            "Logistic Regression"
        )

    st.write(
        "The AI Model was trained to identify potentially fraudulent transactions "
        "based on transaction patterns and risk-related features."
    )

    
    #Transaction Summary

    st.subheader("📋 Transaction Summary")

    st.write(f"💰 Transaction Amount: ₹{amount:.2f}")
    st.write(f"🕒 Transaction Hour: {transaction_hour}:00")
    st.write(f"🛒 Merchant Category: {merchant_Category}")
    st.write(f"🌍 Foreign Transaction: {foreign_transaction}")
    st.write(f"📍  Location Mismatch: {location_mismatch}")
    st.write(f"📱 Device Trust Score: {device_trust_score}/100")
    st.write(f"🔄 Transaction in Last 24 Hours:{velocity_last_24h}")
    st.write(f"🙎🏻‍♂️ Cardholder Age:{cardholder_age}")

    
    
    # Display Result
    if prediction[0] == 1:
        st.error("🚨 Fraud Transaction Detected!")
    else:
        st.success("✅ Genuine Transaction")


    # Download Transaction Report
    st.subheader("💌 Transaction Report")

    report_data = pd.DataFrame([{
        "Developed By": "Saurabh Gaikwad",
        "Transaction Amount": amount,
        "Transaction Hour": transaction_hour,
        "Merchant category": merchant_Category,
        "Foreign Transaction": foreign_transaction,
        "Location Mismatch": location_mismatch,
        "Device Trust score": device_trust_score,
        "Transaction Last 24 Hours": velocity_last_24h,
        "Cardholder Age": cardholder_age,
        "Fraud Probability": round(fraud_probability, 2),
        "Risk Level": (
            "Low Risk"
            if fraud_probability < 30
            else "Medium Risk"
            if fraud_probability < 70
            else "High Risk"
        ),
        "Final Result": (
            "Fraud Transaction"
            if prediction[0] == 1
            else "Genuine Transaction"
        )
    }])

    csv_report = report_data.to_csv(index=False)

    st.download_button(
        "💌 Download Transaction Report",
        csv_report,
        "NextGen_Bank_Transaction_Report.csv",
        "text/csv"
    )


    # Project Footer
    st.markdown("---")
    st.markdown("### 🏦 NextGen Bank AI")
    st.write("AI-Powered Fraud Detection System")
    st.caption("Developed by Saurabh Gaikwad | Data Analyst / AI Project")
   
        
            
            
        
    
    
        



