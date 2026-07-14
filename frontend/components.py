import streamlit as st

def product_card(product):

    st.markdown(
        f"""
        <div class="product-card">

        <h4>{product['title']}</h4>

        ⭐ {product['rating']}

        <br>

        💰 ₹{product['price']}

        <br>

        🏷 {product['brand']}

        <br><br>

        {product['description'][:180]}...

        </div>
        """,
        unsafe_allow_html=True,
    )