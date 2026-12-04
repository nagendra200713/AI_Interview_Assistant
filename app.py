import streamlit as st
from groq import Groq

st.set_page_config(page_title="💛AI_INTERVIEW_ASSIST💛")
st.title("AI_INTERVIEW ASSIST💛")
st.caption ("NagendraKumar")
#selecbox iruku.... 
role=st.selectbox("JOB_ROLE😎",
                  ["Python devloper",
                   "Java developer",
                   "Data analyst",
                  "Full stack developer"])
level=st.selectbox("Level🥷",
                   ["Beginner",
                    "Intermediate",
                    "Advanced"])
#sidebar tap1 iruku.....
with st.sidebar.expander("👤 Your Profile", expanded=False):
  # st.subheader("personal details")
  # NAME =st.text_input("Name")
  # AGE=st.text_input("Age")
  # COLLEGE=st.text_input("College")
  # YEAR=st.selectbox("Year📅",
  #                   ["1st","2nd","3rd","4th"])
  # INTRO=st.text_input("Intro")
  if st.button("Save"):
    st.write("Name:","Nagendrakumar A")
    # st.write("Age:",19)
    # st.write("College:",Sethu Institue of technology)
    # st.write("Year:",3rd-year)
    # st.write("Introduction For yourself",INTRO)
#tap 2 iruku......
with st.sidebar.expander("📋Project_Description", expanded=False):
  st.subheader("Project_details")
  Project_Title=st.text_input("Project_title")
  Explanation=st.text_input("Explain your project")
  if st.button("Submit"):
  # st.success("Done ✅") 
    st.write("Title:", Project_Title)
    st.write("Explanation", Explanation)
  #api_key iruku .......
key = st.secrets["GROQ_API_KEY"]
Client= Groq(api_key = key)

prompt = level + "level Interview based 5 Questions for this" + role 
#model iruku....

models = st.sidebar.radio ("AI_MODEL🤖",
                           ["OPEN_AI",
                            "QWEN_AI"
                            # "META"
                           ]) 
Model={
  "OPEN_AI":"openai/gpt-oss-120b",
  "QWEN_AI":"qwen/qwen3.8-27b"
  # "META":"meta-llama/llama-prompt-guard-2-22m"
  
}
#button iruku......
if st.button("Generate reponse"):
  with st.spinner("Loading...🏃🏃"):
    response=Client.chat.completions.create(
      model =Model[models],   
 # Ai content iruku 😒🙄  
      messages =[{
        "role":"system",
        "content":"you are the 10 years experienced technical interviewer"
    },
               {
         "role":"user",
         "content":prompt
              }],
      temperature=0.7 )
    output=response.choices[0].message.content
    st.write(output)
    




