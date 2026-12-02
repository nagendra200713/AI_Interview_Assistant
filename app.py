import streamlit as st
from groq import Groq

st.set_page_config(page_title="💛AI_INTERVIEW_ASSIST💛")
st.title("💛AI_INTERVIEW_ASSIST💛")
st.caption ("NagendraKumar")

role=st.selectbox("JOB_ROLE😎",
                  ["Python devloper",
                   "Java developer",
                   "Data analyst",
                  "Full stack developer"])
