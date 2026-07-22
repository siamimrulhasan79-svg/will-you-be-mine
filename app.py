import streamlit as st
import random

st.set_page_config(page_title="Will you be mine?", page_icon="🐾")

if 'yes_clicked' not in st.state_defaults:
    st.session_state.yes_clicked = False

if not st.session_state.yes_clicked:
    st.title("Will you be mine? 🐾")
    st.write("asked by a very small, very serious cat")
    
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdW0ycGF4MmZuaDZ1Nm12Z3Iza2N2aXp0eDZocjB3YTh4Z3E4OHZwOCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/CjmvTCZf2U3p09Cn0h/giphy.gif")

    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Yes 💕", use_container_width=True):
            st.session_state.yes_clicked = True
            st.rerun()
            
    with col2:
        if st.button("No 💔", use_container_width=True):
            messages = ["Are you sure? 🥺", "Think again! 🌸", "Don't be cold! 😿"]
            st.warning(random.choice(messages))

else:
    st.title("Yayyy! I love you! ❤️🥰")
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOHIwdWd3NHRyeTlneW8xOW04OWg1MWw4dzE3OHdtbmdxeDFwM2g4ayZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/K1tgb1IUeBOQw/giphy.gif")
