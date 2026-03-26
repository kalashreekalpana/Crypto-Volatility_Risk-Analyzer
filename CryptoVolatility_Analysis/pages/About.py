import streamlit as st

st.set_page_config(page_title="About", layout="wide")

# 🔥 Header
st.markdown("""
<h1 style="color:#38bdf8; font-size:48px; font-weight:700;">
    🚀 Crypto Volatility & Risk Analyzer
</h1>
""", unsafe_allow_html=True)

# 🔹 Description
st.markdown("""
The **Crypto Volatility & Risk Analyzer** helps traders understand market fluctuations and make smart investment decisions.

### 🔍 Features:
- Track real-time crypto prices  
- Analyze historical volatility  
- Calculate risk metrics  
- Compare multiple cryptocurrencies  

### 🛠 Built With:
- Python  
- Streamlit  
- Pandas & NumPy  
- Plotly  
- CoinGecko API  

### 🎯 Purpose:
To help users minimize risk and maximize opportunities in crypto trading.
""")

# 🔥 Coins Display
cols = st.columns(6)

coins = [
    ("Bitcoin", "https://assets.coingecko.com/coins/images/1/large/bitcoin.png"),
    ("Ethereum", "https://assets.coingecko.com/coins/images/279/large/ethereum.png"),
    ("Solana", "https://assets.coingecko.com/coins/images/4128/large/solana.png"),
    ("Cardano", "https://assets.coingecko.com/coins/images/975/large/cardano.png"),
    ("Tron", "https://assets.coingecko.com/coins/images/1094/large/tron-logo.png"),
    ("Dogecoin", "https://assets.coingecko.com/coins/images/5/large/dogecoin.png"),
]

for col, (name, url) in zip(cols, coins):
    with col:
        st.image(url, caption=name, use_container_width=True)

# 🔥 Navigation Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("⬅ Back to Home"):
        st.switch_page("app.py")

with col2:
    if st.button("Go to Dashboard ➡"):
        st.switch_page("pages/Dashboard.py")