import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Shopping Assistant",
    page_icon="🛍️",
    layout="wide"
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
with st.sidebar:
    st.title("🛍️ AI Shopping Assistant")

    st.markdown("---")

    st.subheader("🚀 Features")

    st.success("Text Search")
    st.success("Image Search")
    st.success("Metadata Filtering")
    st.success("Conversation Memory")
    st.success("Similar Product Search")

    st.markdown("---")

    if st.button("🗑 Clear Chat", use_container_width=True):
        try:
            requests.post(f"{API_URL}/clear-chat")
        except:
            pass

        st.session_state.messages = []
        st.rerun()

# --------------------------------------------------
# Main Title
# --------------------------------------------------
st.title("🛍️ Multimodal AI Shopping Assistant")

st.caption(
    "Search products using text or images powered by Gemini Vision + RAG."
)

st.markdown("---")

# --------------------------------------------------
# Session State
# --------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Welcome Message
# --------------------------------------------------
if len(st.session_state.messages) == 0:
    st.info(
        """
👋 **Welcome!**

You can:

- 📷 Upload a product image
- 💬 Ask questions about products
- 🔍 Search similar products
- 🤖 Get AI-powered recommendations
"""
    )

# --------------------------------------------------
# Display Previous Chat
# --------------------------------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message.get("image") is not None:
            st.image(message["image"], width=220)

        st.markdown(message["content"])

# --------------------------------------------------
# Image Upload
# --------------------------------------------------
uploaded_image = st.file_uploader(
    "📷 Upload Product Image (Optional)",
    type=["jpg", "jpeg", "png"]
)

# --------------------------------------------------
# Chat Input
# --------------------------------------------------
prompt = st.chat_input("Ask anything about products...")

# --------------------------------------------------
# Handle User Query
# --------------------------------------------------
if prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
            "image": uploaded_image
        }
    )

    # Display user message
    with st.chat_message("user"):

        if uploaded_image:
            st.image(uploaded_image, width=220)

        st.markdown(prompt)

    # Assistant Response
    with st.chat_message("assistant"):

        try:

            with st.spinner("🤖 Thinking..."):

                # ---------------- Image Query ---------------- #

                if uploaded_image:

                    files = {
                        "image": (
                            uploaded_image.name,
                            uploaded_image,
                            uploaded_image.type
                        )
                    }

                    data = {
                        "question": prompt
                    }

                    response = requests.post(
                        f"{API_URL}/chat-with-image",
                        files=files,
                        data=data
                    )

                # ---------------- Text Query ---------------- #

                else:

                    response = requests.post(
                        f"{API_URL}/chat",
                        json={
                            "question": prompt
                        }
                    )

                if response.status_code == 200:

                    answer = response.json()["answer"]

                else:

                    answer = f"❌ Error : {response.text}"

        except requests.exceptions.ConnectionError:

            answer = "❌ Cannot connect to backend. Make sure FastAPI server is running."

        except Exception as e:

            answer = f"❌ {str(e)}"

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")

st.caption(
    "Built with ❤️ using FastAPI • Streamlit • Gemini • ChromaDB • LangChain"
)