import streamlit as st
import time

# पेजचा रंग आणि टायटल सेट करणे
st.set_page_config(page_title="Charm AI Assistant", page_icon="✨", layout="centered")

# सुंदर रंगीत बॅनर (Header Box)
st.markdown("""
    <div style="background: linear-gradient(90deg, #ff6b6b, #5f27cd); padding: 20px; border-radius: 15px; text-align: center; color: white;">
        <h1>✨ Charm AI - Smart Assistant ✨</h1>
        <p>ChatGPT सारखा तुमचा स्वतःचा रंगीत AI चॅटबॉट!</p>
    </div>
    <br>
""", unsafe_allow_html=True)

# माहिती देणारे रंगीत बॉक्सेस (3 Columns)
col1, col2, col3 = st.columns(3)
with col1:
    st.info("☕ **कॅफे मेन्यू**\n\nमेन्यू आणि किंमती विचारा")
with col2:
    st.success("🤖 **AI रोडमॅप**\n\nMAANG बद्दल माहिती घ्या")
with col3:
    st.warning("💡 **मदत**\n\n'hi' किंवा 'help' टाईप करा")

st.divider()

# चॅट हिस्ट्री लक्षात ठेवण्यासाठी (ChatGPT सारखे जुने मेसेज दिसण्यासाठी)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "नमस्कार! मी तुमचा **Charm AI** असिस्टंट आहे. आज मी तुम्हाला कशी मदत करू शकतो?"}
    ]

# जुने मेसेज स्क्रीनवर दाखवणे
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ChatGPT सारखा खाली असणारा सर्च/चॅट बॉक्स (Chat Input)
user_input = st.chat_input("येथे तुमचा प्रश्न टाईप करा (उदा. menu, ai, hello)...")

if user_input:
    # युजरचा मेसेज दाखवा आणि सेव्ह करा
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # बॉटचे उत्तर तयार करणे
    query = user_input.lower()
    if "menu" in query or "coffee" in query or "cafe" in query:
        reply = "☕ **Charm Cafe चा आजचा खास मेन्यू:**\n- कॉफी: ₹80\n- चहा: ₹40\n- बर्गर: ₹150\n- केक: ₹100"
    elif "ai" in query or "maang" in query:
        reply = "🚀 **MAANG AI Engineer बनण्यासाठी:** दररोज Python, DSA आणि AI प्रोजेक्ट्सचा सराव करा. तुम्ही नक्की यशस्वी व्हाल!"
    elif "hi" in query or "hello" in query or "namaskar" in query:
        reply = "नमस्कार! कसे आहात? तुम्ही मला कॅफे मेन्यू किंवा AI बद्दल काहीही विचारू शकता!"
    else:
        reply = f"तुम्ही विचारले: **'{user_input}'**. मी सध्या शिकत आहे, पण लवकरच मी खऱ्या AI सारखी सर्व उत्तरे देईन! 😊"

    # बॉटचे उत्तर टाईप होत असल्यासारखे दाखवणे
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for chunk in reply.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
