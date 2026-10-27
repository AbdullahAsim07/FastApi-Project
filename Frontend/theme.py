import streamlit as st

def inject_premium_css():
    """Dashboard ki dark premium look aur global styling ke liye function"""
    st.markdown("""
        <style>
        /* Main application background aur text colors */
        .stApp { background-color: #0b0e14; color: #adbac7; }
        h1 { font-family: 'Inter', sans-serif; font-weight: 800; color: #ffffff; letter-spacing: -1px; }
        
        /* Modern Premium Grid Card Styling */
        .product-card {
            background-color: #151b23;
            border: 1px solid #30363d;
            border-radius: 12px;
            padding: 22px;
            margin-bottom: 16px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
            transition: transform 0.2s, border-color 0.2s, box-shadow 0.2s;
        }
        /* Card Hover Glow Effect */
        .product-card:hover {
            border-color: #58a6ff;
            transform: translateY(-3px);
            box-shadow: 0 6px 12px rgba(88, 166, 255, 0.15);
        }
        
        /* Badge Status Pill */
        .badge {
            background-color: #21262d;
            color: #58a6ff;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.5px;
        }
        
        /* Streamlit forms background container override */
        div[data-testid="stForm"] {
            border: 1px solid #30363d !important;
            border-radius: 12px;
            padding: 24px;
            background-color: #151b23;
        }
        </style>
    """, unsafe_allow_html=True)

def render_product_card(p_id, name, category, price, stock):
    """Har product ke card layout ka HTML design component"""
    stock_color = "#ff7b72" if stock == 0 else "#56d364"
    st.markdown(f"""
    <div class="product-card">
        <span class="badge">ID: {p_id}</span>
        <h3 style='color:#f0f6fc; margin: 12px 0 4px 0; font-weight:700;'>{name}</h3>
        <p style='color:#8b949e; font-size:13px; margin-bottom:18px;'>📁 Category: {category}</p>
        <hr style='border:0; border-top:1px solid #30363d; margin:12px 0;'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div><span style='font-size:11px; color:#8b949e; font-weight:600;'>UNIT PRICE</span><br><b style='color:#ffffff; font-size:20px;'>${price:.2f}</b></div>
            <div style='text-align:right;'><span style='font-size:11px; color:#8b949e; font-weight:600;'>STOCK AVAILABILITY</span><br><b style='color:{stock_color}; font-size:20px;'>{stock} units</b></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
