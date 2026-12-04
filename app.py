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
level=st.selectbox("Level🥷",
                   ["Beginner",
                    "Intermediate",
                    "Advanced"])
PROFILE=st.selectbox("PROFILE", 
                 [ " st.sidebar.text_input ("Name:") "])
                 # [,
                 # "No_Year",
                 # "Collage_Name"])
key =st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt = level + "level Interview based 5 Questions for this" + role 

if st.button("Generate reponse"):
  response=client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages =[{
      "role":"system",
      "content":"you are the 10 years experienced technical interviewer"
    },
               {
       "role":"system",
       "content":prompt
              }],
    temperature=0.7 )
  output=response.choices[0].message.content
  st.write(output)




