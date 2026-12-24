import streamlit as st
import os

st.set_page_config(
    page_title="Happy Birthday My Love ❤️",
    page_icon="🎂",
    layout="centered"
)

# ================= CUSTOM CSS =================
st.markdown("""
<style>
@import url('https://googleapis.com');

.stApp {
    background: linear-gradient(135deg, #1b0c24 0%, #4a1942 50%, #893168 100%);
    color: white;
    font-family: 'Poppins', sans-serif;
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 780px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

@keyframes heartbeat {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.18); }
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.card {
    background: rgba(255, 255, 255, 0.09);
    border: 1px solid rgba(255, 192, 218, 0.35);
    border-radius: 25px;
    padding: 35px 25px;
    text-align: center;
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.35);
    backdrop-filter: blur(12px);
    animation: fadeIn 0.8s ease-out;
    margin-bottom: 22px;
}

.title-script {
    font-family: 'Great Vibes', cursive;
    font-size: 62px;
    color: #ffc2dc;
    margin: 5px 0;
    line-height: 1.2;
}

.subtitle {
    font-family: 'Playfair Display', serif;
    font-size: 28px;
    color: #ffe6f0;
    margin-bottom: 12px;
}

.heart {
    font-size: 48px;
    display: inline-block;
    animation: heartbeat 1.2s infinite;
}

.msg-text {
    font-size: 16px;
    line-height: 1.9;
    color: #fff0f6;
}

.photo-caption {
    text-align: center;
    font-size: 15px;
    font-weight: 600;
    color: #ffd1e6;
    margin-top: 8px;
}

/* Surprise Button */
.stButton > button {
    background: linear-gradient(90deg, #ff4b8b, #ff85b3);
    color: white;
    border: none;
    border-radius: 35px;
    padding: 15px 30px;
    font-size: 18px;
    font-weight: 600;
    width: 100%;
    box-shadow: 0 8px 25px rgba(255, 75, 139, 0.45);
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.03);
    box-shadow: 0 10px 30px rgba(255, 133, 179, 0.7);
    color: white;
}

/* Round corners for images */
img {
    border-radius: 20px;
    border: 3px solid rgba(255, 192, 218, 0.6);
    box-shadow: 0 10px 25px rgba(0,0,0,0.4);
}
</style>
""", unsafe_allow_html=True)

# ================= 1. ON ENTER: BALLOONS & STARS =================
if "entered" not in st.session_state:
    st.session_state.entered = True
    st.balloons()
    st.snow()

# ================= 2. WELCOME CARD =================
st.markdown("""
<div class="card">
<div style="font-size: 26px;">✨ 🌟 ✨ 🎂 ✨ 🌟 ✨</div>
<div class="heart">❤️</div>
<div class="title-script">Happy Birthday!</div>
<div class="subtitle">My Beautiful Princess 👑</div>
<div class="msg-text">
Aaj ka din bohat khaas hai kyun ke aaj meri zindagi ki sab se pyari insan ka birthday hai! 💖
</div>
</div>
""", unsafe_allow_html=True)

# ================= 3. SURPRISE BUTTON =================
if st.button("🎁 Click Here For Your Special Surprise ❤️"):
    st.balloons()
    
    # --- PHOTOS SECTION ---
    st.markdown("""
<div class="card" style="padding-bottom: 20px;">
<h2 style="font-family: 'Playfair Display', serif; color: #ffc2dc; margin-bottom: 20px;">
Us Together 💕
</h2>
</div>
""", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if os.path.exists("me.jpeg"):
            st.image("me.jpeg", use_container_width=True)
        else:
            st.info("📸 Folder mein 'me.jpeg' rakhein")
        st.markdown('<div class="photo-caption">Yours Forever ❤️</div>', unsafe_allow_html=True)
        
    with col2:
        if os.path.exists("her.jpeg"):
            st.image("her.jpeg", use_container_width=True)
        else:
            st.info("📸 Folder mein 'her.jpeg' rakhein")
        st.markdown('<div class="photo-caption">My Birthday Queen 👑</div>', unsafe_allow_html=True)

    st.write("")

    # --- LOVE LETTER & WISHES SECTION ---
    st.markdown("""
<div class="card">
<div style="font-size: 45px;">💌</div>
<h2 style="font-family: 'Playfair Display', serif; color: #ffc2dc;">A Special Letter & Wish For You</h2>
<div class="msg-text">
Meri Jaan, <br><br>
Aapke aane se meri zindagi mein khushiyan aur sukoon aa gaya hai. Aapki muskurahat mere liye duniya ki sab se qeemti cheez hai. 🌸
<br><br>
<b>Meri Birthday Wish:</b><br>
Allah aapko hamesha khush rakhe, aapki har jaiz khwahish poori kare, aur hum hamesha aise hi saath muskurate rahein. Ameen! 🤲✨
<br><br>
<h3 style="color: #ffb3d1;">Happy Birthday Once Again, I Love You! ❤️</h3>
</div>
</div>
""", unsafe_allow_html=True)
