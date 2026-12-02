import streamlit as st
from groq import Groq

st.set_page_config(page_title="💛AI_INTERVIEW_ASSIST💛")
st.title("💛AI_INTERVIEW_ASSIST💛")
st.caption ("NagendraKumar")

# role=st.selectbox("JOB_ROLE😎",
#                   ["Python devloper",
#                    "Java developer",
#                    "Data analyst",
#                   "Full stack developer"])
key =st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt =st.text_input("Enter your search keyword") #+ role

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


st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101827;
}

/* Main title */
h1 {
    color: #00D4FF;
    text-align: center;
    font-size: 40px;
}

/* Search box */
.stTextInput input {
    background-color: white;
    color: black;
    border-radius: 10px;
}

/* Buttons */
.stButton button {
    background-color: #007BFF;
    color: white;
    border-radius: 10px;
    border: none;
}

/* Text */
p {
    color: white;
}

</style>
""", unsafe_allow_html=True)

