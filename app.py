import streamlit as st
import pandas as pd
import numpy as np

st.title("🛡️ FinFraudGuard")
st.markdown("**Fintech Fraud Risk Dashboard**")

n = st.slider("Transactions", 500, 2000, 1000)
if st.button("🚨 Generate & Analyze"):
    np.random.seed(42)
    df = pd.DataFrame({
        'user_id': np.random.randint(1000,1100,n),
        'amount': np.random.exponential(200,n)
    })
    
    # Inject fraud
    fraud = np.random.choice(df.index, int(0.05*n))
    df.loc[fraud, 'amount'] *= 20
    
    # Risk rules
    df['risk_score'] = (df.amount > 5000).astype(int)
    
    col1,col2 = st.columns(2)
    col1.metric("🚨 High Risk", df.risk_score.sum())
    col2.metric("📊 Total", len(df))
    
    st.bar_chart(df.risk_score.value_counts())
    st.dataframe(df.nlargest(10,'amount'))
    
    st.download_button("📥 Download Report", df.to_csv(index=False), "fraud_report.csv")
