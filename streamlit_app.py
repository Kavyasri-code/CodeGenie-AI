import streamlit as st
import asyncio
from app.generator import generate_code

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="CodeGenie AI",
    page_icon="🧞",
    layout="wide"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main Background */

.stApp{
    background: linear-gradient(
        135deg,
        #F8F4FF 0%,
        #EFE7FF 30%,
        #F3E8FF 60%,
        #F8F4FF 100%
    );
}

/* Main Container */

.block-container{
    max-width: 1100px;
    padding-top: 2rem;
}

/* Sidebar */

[data-testid="stSidebar"]{
    background: linear-gradient(
        180deg,
        #CDB4DB,
        #B8C0FF
    );
    border-right: none;
}

[data-testid="stSidebar"] *{
    color: white;
}

/* Title */

.title{
    text-align: center;
    font-size: 70px;
    font-weight: 800;
    color: #000000;
    margin-bottom: 5px;
}

/* Subtitle */

.subtitle{
    text-align:center;
    color:#5E548E;
    font-size:22px;
    margin-bottom:30px;
}

/* Floating Orb */

.orb{
    width:180px;
    height:180px;

    border-radius:50%;
    margin:auto;

    background:
    radial-gradient(circle,
    rgba(186,104,200,0.9) 0%,
    rgba(157,78,221,0.4) 40%,
    transparent 75%);

    animation: float 4s ease-in-out infinite;

    box-shadow:
    0 0 60px rgba(186,104,200,.6),
    0 0 100px rgba(157,78,221,.4);
}

@keyframes float{
    0%{transform:translateY(0);}
    50%{transform:translateY(-20px);}
    100%{transform:translateY(0);}
}

/* Chat Messages */

[data-testid="stChatMessage"]{
    background: rgba(255,255,255,.60);

    backdrop-filter: blur(15px);

    border-radius: 25px;

    padding: 12px;

    box-shadow: 0px 8px 20px rgba(0,0,0,.06);

    margin-bottom: 15px;
}

/* Buttons */

.stButton button{
    border-radius: 20px;
    border: none;

    background: linear-gradient(
        90deg,
        #9D4EDD,
        #C77DFF
    );

    color: white;
    font-weight: 600;
    padding: 0.5rem;
}

.stButton button:hover{
    transform: scale(1.02);
}

/* Download Button */

.stDownloadButton button{
    border-radius:20px;

    background: linear-gradient(
        90deg,
        #7B2CBF,
        #9D4EDD
    );

    color:white;
}

/* Chat Input */

.stChatInputContainer{
    border-radius:25px;
}

</style>
""", unsafe_allow_html=True)

# ================= ASYNC =================

def run_async(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()

# ================= SESSION STATE =================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

if "saved_snippets" not in st.session_state:
    st.session_state.saved_snippets = []

# ================= SIDEBAR =================

with st.sidebar:

    st.markdown("## 🧞 CodeGenie AI")

    if st.button(
        "🪄 Start New Spell",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### 📜 Genie Memories")

    if len(st.session_state.history) == 0:
        st.caption("No memories yet")

    for idx, item in enumerate(
            reversed(st.session_state.history)):

        st.button(
            f"✨ {item}",
            key=f"history_{idx}",
            use_container_width=True
        )

    st.divider()

    st.markdown("### 🔮 Code Vault")

    if len(st.session_state.saved_snippets) == 0:
        st.caption("No saved spells")

    for idx, snippet in enumerate(
            reversed(st.session_state.saved_snippets)):

        st.button(
            f"⭐ Spell {idx+1}",
            key=f"snippet_{idx}",
            use_container_width=True
        )

# ================= HEADER =================

st.markdown(
    "<div class='title'>🧞 CodeGenie AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Crafted by AI. Perfected by Review.</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='orb'></div>",
    unsafe_allow_html=True
)

st.write("")

# ================= CHAT HISTORY =================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if msg["role"] == "assistant":
            st.code(msg["content"])
        else:
            st.markdown(msg["content"])

# ================= CHAT INPUT =================

prompt = st.chat_input(
    "✨ Ask CodeGenie anything..."
)

# ================= GENERATE RESPONSE =================

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.session_state.history.append(prompt[:40])

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("🧞 Summoning code magic..."):

            response = run_async(
                generate_code(prompt)
            )

        st.code(response)

        if st.button("⭐ Save to Code Vault"):
            st.session_state.saved_snippets.append(
                response
            )
            st.success("Saved to Code Vault!")

        extension = "txt"

        p = prompt.lower()

        if "python" in p:
            extension = "py"
        elif "java" in p:
            extension = "java"
        elif "html" in p:
            extension = "html"
        elif "javascript" in p:
            extension = "js"
        elif "c++" in p:
            extension = "cpp"
        elif " c " in p:
            extension = "c"

        st.download_button(
            "📥 Download Code",
            data=response,
            file_name=f"generated_code.{extension}",
            mime="text/plain"
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })