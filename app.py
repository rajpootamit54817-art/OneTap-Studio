import streamlit as st

st.title("OneTap Studio")

st.header("🖼️ Text to Image")
prompt = st.text_input("Enter prompt:")
if st.button("Generate Image"):
    st.write("Image generated for:", prompt)

st.header("📝 AI Caption")
caption_input = st.text_area("Enter text:")
if st.button("Generate Caption"):
    st.write("Generated caption:", caption_input)
