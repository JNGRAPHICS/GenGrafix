import streamlit as st
import google.generativeai as genai

# Setup AI
genai.configure(api_key="API_KEY_YAKO")
model = genai.GenerativeModel('gemini-3-flash-preview')

st.title("🎨 AI-Grafix Assistant")
st.subheader("Tengeneza matangazo yako kwa dakika 1!")

user_input = st.text_input("Unataka bango la nini leo?")

if st.button("Tengeneza"):
    # Hapa AI inatoa maelekezo ya jinsi ya kupanga bango
    prompt = f"Toa maelekezo mafupi ya rangi na maandishi kwa ajili ya tangazo hili: {user_input}"
    response = model.generate_content(prompt)
    st.success("Hivi ndivyo bango lako linatakiwa liwe:")
    st.write(response.text)
    
    # Baadaye unaweza kuongeza Image Generation hapa