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
   
  st.write("Name:Nagendrakumar A 😁")
  st.write("Age:19 😎")
  st.write("College:")
  st.write("Sethu Institue of technology 😒")
  st.write("Year:3rd-year 😒")
  st.write("Intro: 👌")
  st.write("""Hello, my name is Nagendrakumar A.
I am currently pursuing my 3rd year B.Tech in Artificial Intelligence and Data Science at Sethu Institute of Technology.""")
  
#tap 2 iruku......
with st.sidebar.expander("📋Project_Description", expanded=False):
  st.write("Title:")
  st.write(" AI_INTERVIEW ASSISTANT")
  st.write("Explanation:")
  st.write("""AI Interview Assistant is an AI-powered application designed to help students prepare for job interviews.
It generates interview questions based on the user's profile, skills, and project details.
It uses AI models such as OpenAI and Qwen to provide intelligent answers and feedback.
It helps users improve their technical knowledge, communication skills, and interview confidence.""")
  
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
    




