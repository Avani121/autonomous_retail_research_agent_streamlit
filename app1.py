import streamlit as st
from research_runner import run_research
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import tempfile
import time

st.set_page_config(page_title="Retail Research AI", layout="wide")

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>

.stApp{
background: linear-gradient(-45deg,#84fab0,#8fd3f4,#a6c1ee,#fbc2eb);
background-size: 400% 400%;
animation: gradient 12s ease infinite;
}

@keyframes gradient {
0% {background-position:0% 50%;}
50% {background-position:100% 50%;}
100% {background-position:0% 50%;}
}

/* MAIN TITLE */
.title{
text-align:center;
font-size:60px;
font-weight:bold;
color:#1f2c4c;
}

/* SUBTITLE */
.subtitle{
text-align:center;
font-size:26px;
color:#2c3e50;
margin-bottom:30px;
}

/* INPUT BOX TEXT */
.stTextInput label{
font-size:24px !important;
font-weight:bold;
}

/* BUTTON SIZE */
.stButton button{
font-size:22px;
padding:10px 30px;
border-radius:10px;
}

/* RETAIL INSIGHT CARD */
.card{
background:white;
padding:30px;
border-radius:15px;
box-shadow:0px 6px 20px rgba(0,0,0,0.15);
margin-top:15px;
font-size:22px;
}

/* AGENT BOX */
.agent-box{
background:#ffffffcc;
padding:18px;
border-radius:12px;
box-shadow:0px 4px 12px rgba(0,0,0,0.1);
margin-top:12px;
font-size:22px;
}

/* SUBHEADERS */
h2{
font-size:36px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown('<p class="title">🛍 Autonomous Retail Research AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">⚡ Multi-Agent AI that researches Retail Industry Trends</p>', unsafe_allow_html=True)

# ---------- CACHE ----------
@st.cache_data
def cached_research(topic):
    return run_research(topic)

# ---------- INPUT ----------
topic = st.text_input("🔎 Enter Retail Research Topic")

# ---------- BUTTON ----------
if st.button("🚀 Run AI Research"):

    if topic:

        progress = st.progress(0)

        st.subheader("🤖 AI Agent Activity")

        agent_box = st.empty()

        with st.spinner("AI Agents are working..."):

            agent_box.markdown(
            '<div class="agent-box">🔍 <b>Research Agent:</b> Searching retail industry data...</div>',
            unsafe_allow_html=True)

            progress.progress(20)
            time.sleep(1)

            agent_box.markdown(
            '<div class="agent-box">🌐 <b>Research Agent:</b> Collecting latest market trends...</div>',
            unsafe_allow_html=True)

            progress.progress(50)
            time.sleep(1)

            agent_box.markdown(
            '<div class="agent-box">📊 <b>Analysis Agent:</b> Analyzing collected insights...</div>',
            unsafe_allow_html=True)

            progress.progress(80)

            result = cached_research(topic)

            agent_box.markdown(
            '<div class="agent-box">✅ <b>Analysis Agent:</b> Research summary completed.</div>',
            unsafe_allow_html=True)

            progress.progress(100)

        st.success("✅ Research Completed")

        # ---------- RETAIL INSIGHTS ----------
        st.subheader("📊 Retail Insights")

        st.markdown('<div class="card">', unsafe_allow_html=True)

        points = result.split("\n")

        for p in points:
            if p.strip():
                st.markdown(f"🔹 {p}")

        st.markdown('</div>', unsafe_allow_html=True)

        # ---------- PDF ----------
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

        c = canvas.Canvas(temp_file.name, pagesize=letter)
        y = 750

        for line in points:
            if line.strip():
                c.drawString(50, y, line)
                y -= 20

        c.save()

        with open(temp_file.name, "rb") as f:
            st.download_button(
                label="📥 Download Research PDF",
                data=f,
                file_name="retail_research_report.pdf",
                mime="application/pdf"
            )

    else:
        st.warning("⚠ Please enter a research topic.")