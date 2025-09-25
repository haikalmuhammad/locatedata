import streamlit as st

# --- App Config ---
st.set_page_config(
    page_title="Locatedata Prototype",
    page_icon="📊",
    layout="centered"
)

# --- Landing Page ---
st.title("📍 Locatedata Prototype")
st.subheader("Your one-stop platform for exploring and analyzing location datasets.")

st.markdown("""
Welcome to **Locatedata** — a closed marketplace prototype where you can:
- 🔑 **Log in** securely to save your datasets and queries.  
- 🗂️ **Browse sample datasets** provided by the founder.  
- ⬆️ **Upload your own data** (CSV, XLSX, GeoJSON).  
- 💬 **Ask questions in plain English** → we translate to SQL.  
- 📊 **Visualize results** in tables, charts, and maps.  

This is the **first sprint build**: a foundation for testing the full user journey.
""")

st.info("Use the sidebar (left) to navigate as new features are added.")


