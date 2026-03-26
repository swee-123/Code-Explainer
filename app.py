import streamlit as st
from groq import Groq
import os
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("💻 AI Code Explainer (Groq)")

code_input = st.text_area("Enter your code here:", height=200)

if st.button("Explain Code"):
    if code_input.strip() == "":
        st.warning("Please enter some code.")
    else:
        with st.spinner("Generating explanation..."):

            prompt = f"""
Explain the following code in simple English.
Also give line-by-line explanation.

Code:
{code_input}
"""

            try:
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )

                result = response.choices[0].message.content

                st.subheader("Explanation:")
                st.write(result)

            except Exception as e:
                st.error(f"Error: {e}")