import streamlit as st
import pandas as pd
import time
from orchestrator import ModelManager
import plotly.express as px
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(
    page_title="AI Text Guard | Guardian Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1e2227;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #3e444b;
    }
    .security-card {
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid;
        background-color: #161b22;
        margin-bottom: 15px;
    }
    .card-spam { border-left-color: #ff4b4b; }
    .card-medical { border-left-color: #00d4ff; }
    .card-gibberish { border-left-color: #ffaa00; }
    .card-valid { border-left-color: #28a745; }
    
    h1, h2, h3 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        background-color: #4b6cb7;
        color: white;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Model Manager
@st.cache_resource
def get_manager():
    return ModelManager()

manager = get_manager()

# Sidebar Navigation
with st.sidebar:
    st.title("🛡️ AI Text Guard")
    st.markdown("---")
    page = st.radio("Navigation", ["Unified Guard", "Batch Auditor"])
    st.markdown("---")
    st.info("System Status: **Active**")
    st.caption("v1.0.0 | Guardian Suite")

# --- Page 1: Unified Guard ---
if page == "Unified Guard":
    st.title("🛡️ Unified Real-time Guard")
    st.markdown("Run a comprehensive security scan across all detection layers.")
    
    input_text = st.text_area("Input Text for Analysis", height=200, placeholder="Paste your text here...")
    
    if st.button("Run Security Check"):
        if input_text.strip() == "":
            st.warning("Please enter text to analyze.")
        else:
            with st.spinner("Analyzing text across all models..."):
                time.sleep(0.5) # Simulate processing
                results = manager.predict_all(input_text)
                
                col1, col2, col3 = st.columns(3)
                
                for i, (key, data) in enumerate(results.items()):
                    with [col1, col2, col3][i]:
                        color_class = f"card-{key}"
                        if key == "gibberish" and data["label"] == "Valid":
                            color_class = "card-valid"
                        
                        confidence_pct = f"{data['confidence']*100:.1f}%"
                        
                        st.markdown(f"""
                        <div class="security-card {color_class}">
                            <h3>{key.upper()} CHECK</h3>
                            <p style="font-size: 24px; font-weight: bold;">{data['label']}</p>
                            <p style="color: #8b949e;">Confidence: {confidence_pct}</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                st.subheader("Analysis Summary")
                st.write(f"Processed snippet: *'{input_text[:100]}...'*" )

# --- Page 2: Batch Auditor ---
elif page == "Batch Auditor":
    st.title("📂 Batch Auditor")
    st.markdown("Upload large datasets for bulk classification and cleaning.")
    
    uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
        
        st.write("Preview of Uploaded Data:")
        st.dataframe(df.head())
        
        text_column = st.selectbox("Select the column containing text", df.columns)
        
        if st.button("Start Bulk Processing"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Implementation for batch processing
            processed_data = []
            for idx, row in df.iterrows():
                text = str(row[text_column])
                res = manager.predict_all(text)
                
                row_res = row.to_dict()
                for k, v in res.items():
                    row_res[f"{k}_label"] = v["label"]
                    row_res[f"{k}_conf"] = v["confidence"]
                
                processed_data.append(row_res)
                
                # Update progress
                progress = (idx + 1) / len(df)
                progress_bar.progress(progress)
                status_text.text(f"Processing row {idx+1} of {len(df)}...")

            out_df = pd.DataFrame(processed_data)
            st.success("Processing Complete!")
            st.dataframe(out_df.head())
            
            csv = out_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Annotated Results",
                data=csv,
                file_name="annotated_results.csv",
                mime="text/csv",
            )