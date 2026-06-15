import streamlit as st
import requests

st.set_page_config(
    page_title ="E-Commerce Store", 
    layout="wide"
)

st.title("🛍️ E-Commerce Store")

url = "https://dummyjson.com/products"

response = requests.get(url)
products = response.json()["products"]

for i in range(0, len(products), 5):

    cols = st.columns(5)

    for j in range(5):

        if i + j < len(products):

            product = products[i + j]

            with cols[j]:

                st.image(product["thumbnail"], width=120)
                st.write(f"**{product['title']}**")
                st.write(f"💰 ${product['price']}")
                st.write(f"🏷️ {product.get('brand', 'No Brand')}")
                st.write(f"⭐ {product['rating']}")
                st.write(f"⭐ {product['stock']}")

                st.button(
                    "Add to Cart",
                    key=f"cart_{product['id']}"
                )