import streamlit as st
from groq import Groq

st.set_page_config(page_title="💛AI_INTERVIEW_ASSIST💛")
st.title("💛AI_INTERVIEW_ASSIST💛")
st.caption ("NagendraKumar")

search = st.text_input("Enter your search keyword")
role=st.selectbox("JOB_ROLE😎",
                  ["Python devloper",
                   "Java developer",
                   "Data analyst",
                  "Full stack developer"])
key =st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt ="Generate 5 interview question and full roadmap  for the role of " + role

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
