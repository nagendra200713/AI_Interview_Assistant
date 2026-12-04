import streamlit as st
from groq import Groq

st.set_page_config(page_title="💛AI_INTERVIEW_ASSIST💛")
st.title("💛AI_INTERVIEW_ASSIST💛")
st.caption ("NagendraKumar")
#selecbox 
role=st.selectbox("JOB_ROLE😎",
                  ["Python devloper",
                   "Java developer",
                   "Data analyst",
                  "Full stack developer"])
level=st.selectbox("Level🥷",
                   ["Beginner",
                    "Intermediate",
                    "Advanced"])
#sidebar
with st.sidebar.expander("👤 Your Profile", expanded=False):
  st.subheader("personal details")
  st.write.text_inupt("Name:"),
  st.write.number_input("Age:"),
  st.write.text_input("College:"),
  st.write.text_input("Introduction For yourself")

#Project_Description=st.sidebar.text_input("Project_Description")

Client= Groq(api_key=my_key)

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
  output=st.spinner(response.choices[0].message.content)
  st.write(output)




