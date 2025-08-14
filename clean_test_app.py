import streamlit as st

st.set_page_config(
    page_title="Clean Test App",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Clean Test App")
st.markdown("### This is a minimal test app for deployment testing")

# Simple test
if st.button("🧪 Test Button"):
    st.success("✅ Button works! App is functioning correctly.")

# Status display
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Status", "✅ Running")
with col2:
    st.metric("Version", "1.0.0")
with col3:
    st.metric("Deployment", "Clean")

st.info("🎯 This clean app should deploy in under 2 minutes!")
st.success("🚀 If you see this, your deployment pipeline is working!")
