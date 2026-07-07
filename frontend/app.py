import streamlit as st

st.set_page_config(
    page_title="Multimodal Ecommerce Assistant",
    layout="wide"
)

st.title("🛍️ Multimodal Ecommerce Assistant")

st.write("Project setup completed successfully!")

category = st.selectbox(
    "Select Category",
    [
        "All Categories"
    ]
)

uploaded_image = st.file_uploader(
    "Upload Product Image",
    type=["jpg", "jpeg", "png"]
)

description = st.text_area(
    "Product Description (Optional)"
)

query = st.text_input(
    "Ask your question"
)

if st.button("Search"):
    st.success("Backend integration coming next...")