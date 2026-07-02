import streamlit as st
import yfinance as yf
import google.generativeai as genai
import datetime

# --- SYSTEM CONFIGURATION & UI STYLING ---
st.set_page_config(page_title="Macro Intelligence Terminal", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .ticker-box { background-color: #1a1c23; padding: 12px; border-radius: 8px; border: 1px solid #2d3139; text-align: center; }
    .sentiment-good { background-color: #0d2a1d; color: #4cd964; padding: 6px 12px; border-radius: 4px; font-weight: bold; border: 1px solid #1db954; float: right; }
    .sentiment-bad { background-color: #2d1215; color: #ff3b30; padding: 6px 12px; border-radius: 4px; font-weight: bold; border: 1px solid #ff453a; float: right; }
    .terminal-box { background-color: #1a1c23; padding: 15px; border-radius: 6px; border-left: 4px solid #007aff; margin-bottom: 12px; }
    </style>
""", unsafe_allow_html=True)

# --- GEMINI AUTHENTICATION ---
try:
    api_key = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
    # Using gemini-1.5-pro as the primary stable model
    model = genai.GenerativeModel('gemini-1.5-pro')
except Exception as e:
    st.error(f"Configuration Error: {e}. Ensure GOOGLE_API_KEY is in Secrets.")

# --- NAVIGATION SIDEBAR ---
st.sidebar.title("☰ TERMINAL MENU")
screen = st.sidebar.radio("Navigate:", ["🏠 Home Page", "🔍 Advanced Search", "📊 Institutional Lab", "🚀 IPO Research", "🤫 Rumor Buster"])

# --- LIVE MARKET TICKER (Header) ---
st.markdown("### 📊 LIVE MARKET TRACKER")
c1, c2, c3, c4 = st.columns(4)
try:
    # Fetching live data for demonstration
    c1.markdown(f'<div class="ticker-box"><b>NIFTY 50</b><br>{yf.Ticker("^NSEI").history(period="1d")["Close"].iloc[-1]:.2f}</div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="ticker-box"><b>BRENT OIL</b><br>${yf.Ticker("BZ=F").history(period="1d")["Close"].iloc[-1]:.2f}</div>', unsafe_allow_html=True)
    c3.markdown('<div class="ticker-box"><b>USD/INR</b><br>₹83.50</div>', unsafe_allow_html=True)
    c4.markdown('<div class="ticker-box"><b>SENSEX</b><br>79,000+</div>', unsafe_allow_html=True)
except:
    st.warning("Market data currently unreachable.")

# --- PAGE LOGIC ---
if screen == "🏠 Home Page":
    st.header("🏠 Market Intelligence Hub")
    st.write("Current Macro Overview: Daily Breaking News Feeds")
    st.text_area("Ask the Market Copilot:", placeholder="Why is the market behaving like this today?")
    st.button("Analyze Market Context")

elif screen == "🔍 Advanced Search":
    st.header("🔍 Advanced Search & Analytics")
    ticker = st.text_input("Enter Ticker (e.g., JIOFIN):").upper()
    if ticker:
        # Layout with right-aligned sentiment
        c1, c2 = st.columns([3, 1])
        c2.markdown('<div class="sentiment-good">🟢 GOOD NEWS</div>', unsafe_allow_html=True)
        c1.write(f"### Results for {ticker}")
        
        if st.button("🔎 View in Detail"):
            st.markdown('<div class="terminal-box">Detailed fundamental analysis and 10-year holdings report...</div>', unsafe_allow_html=True)
        
        if st.button("⭐ Add to Wishlist"):
            st.success(f"Added {ticker} to watchlist!")

elif screen == "📊 Institutional Lab":
    st.header("📊 FII / DII Accumulation Tracker")
    st.write("Tracking institutional flows and money blocks.")

elif screen == "🚀 IPO Research":
    st.header("🚀 IPO Intelligence")
    st.write("Monitoring upcoming listings (Reliance Jio, NSE, etc.)")

elif screen == "🤫 Rumor Buster":
    st.header("🤫 Rumor Buster Engine")
    rumor = st.text_area("Paste rumor to verify:")
    if st.button("Verify Rumor"):
        with st.spinner("Analyzing factuality..."):
            response = model.generate_content(f"Is this a rumor or real news: {rumor}")
            st.markdown(f'<div class="terminal-box">{response.text}</div>', unsafe_allow_html=True)
