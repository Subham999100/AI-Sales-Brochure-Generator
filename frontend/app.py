
from sys import exception
from requests.models import Response
import streamlit as st
import  requests

st.set_page_config(
    page_title="AI Sales Brochure Generator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>

.main{
    padding-top:2rem;
}

.hero{
    text-align:center;
    padding:30px;
}

.hero h1{
    font-size:52px;
    font-weight:800;
    color:#4F8BF9;
}

.hero p{
    font-size:20px;
    color:#6c757d;
}

.box{
    padding:30px;
    border-radius:15px;
    border:1px solid #e6e6e6;
    background-color:#fafafa;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:60px;
}

</style>
""", unsafe_allow_html=True)

# ---------- Hero Section ----------

st.markdown("""
<div class='hero'>
<h1>🤖 AI Sales Brochure Generator</h1>

<p>
Transform any company website into a professional,
AI-generated sales brochure in seconds.
</p>
</div>
""", unsafe_allow_html=True)

# ---------- Input Card ----------

st.markdown("<div class='box'>", unsafe_allow_html=True)

st.subheader("🌐 Company Website")

url = st.text_input(
    "",
    placeholder="https://company.com"
)

generate = st.button(
    "🚀 Generate Brochure",
    use_container_width=True
)

st.markdown("</div>", unsafe_allow_html=True)

# ---------- Output ----------

if generate:

    if not url:

        st.warning("Please enter a website URL.")

    else:
        with st.spinner("🧠 AI is analyzing the website..."):
            try:
                BACKEND_URL = "https://your-render-app.onrender.com"
                response=requests.post(
                    f"{BACKEND_URL}/generate-brochure",
                    json={"url": url}
                )
                data=response.json()
                if data["success"]:
                    st.success("✅ Brochure Generated Successfully!")
                    st.markdown("---")
                    st.markdown(data["brochure"])
                else:
                    st.error(data["error"])
            except Exception as e:
                st.error(f"Error:{e}")


# ---------- Footer ----------

st.markdown("""
<div class='footer'>

Made By Subham

FastAPI • Streamlit • Groq • BeautifulSoup

</div>
""", unsafe_allow_html=True)
