import streamlit as st

st.set_page_config(page_title="Amazon.in Demo", layout="wide")

st.title("🛒 Amazon.in – Simple Demo")

# --- Sample product data ---
products = [
    {
        "name": "Apple iPhone 15",
        "price": "₹69,999",
        "rating": 4.6,
        "image": "https://m.media-amazon.com/images/I/81a0r2xMmIL._SL1500_.jpg"
    },
    {
        "name": "Samsung Galaxy S24",
        "price": "₹74,999",
        "rating": 4.5,
        "image": "https://m.media-amazon.com/images/I/81vxWpPpgNL._SL1500_.jpg"
    },
    {
        "name": "Sony WH-1000XM5 Headphones",
        "price": "₹29,990",
        "rating": 4.7,
        "image": "https://m.media-amazon.com/images/I/61d5vV0dsKL._SL1500_.jpg"
    },
]

# --- Search ---
query = st.text_input("🔍 Search for products")

if query:
    filtered = [p for p in products if query.lower() in p["name"].lower()]
else:
    filtered = products

st.write(f"### Showing {len(filtered)} product(s)")

# --- Display results ---
cols = st.columns(3)

for idx, product in enumerate(filtered):
    with cols[idx % 3]:
        st.image(product["image"], width=200)
        st.subheader(product["name"])
        st.write(f"💰 **Price:** {product['price']}")
        st.write(f"⭐ **Rating:** {product['rating']}")
        st.button("Add to Cart", key=product["name"])
If you want, I can also create:
