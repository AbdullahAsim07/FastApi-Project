import streamlit as st  # type: ignore[import-not-found]
import requests  # type: ignore[import-not-found]
# Hum ne apni nayi design file se components import kar liye
import theme  # type: ignore[import-not-found]

Baseurl = "https://inventory-backend-ktbp.onrender.com/products"

st.set_page_config(
    page_title="Stock Command Center",
    page_icon="⚡",
    layout="wide"
)

# Custom Design UI Injector chalana
theme.inject_premium_css()

# ----------------------------------------------------
# LAYER 1: Top Dashboard Header & Live Analytics Data
# ----------------------------------------------------
st.markdown("# ⚡ Operational Stock Dashboard")
st.caption("Database synchronization layer directly mapped to persistent SQLite store.")
st.markdown("---")

total_items = 0
total_val = 0.0
out_of_stock = 0
product_db = {}

try:
    response = requests.get(Baseurl)
    if response.status_code == 200:
        product_db = response.json()
        total_items = len(product_db)
        for item in product_db.values():
            total_val += (item['price'] * item['stock'])
            if item['stock'] == 0:
                out_of_stock += 1
except Exception:
    pass

# Top Metrics display layer
m_col1, m_col2, m_col3, m_col4 = st.columns(4)
m_col1.metric("Unique Products Lineup", f"{total_items} Types")
m_col2.metric("Total Asset Valuation", f"${total_val:,.2f}")
m_col3.metric(
    "Out of Stock Alerts", 
    f"{out_of_stock} Items", 
    delta="- Action Required" if out_of_stock > 0 else "System Clear",
    delta_color="inverse" if out_of_stock > 0 else "normal"
)
with m_col4:
    st.write("") 
    if st.button("🔄 Sync Live State", use_container_width=True):
        st.rerun()

st.write("")
st.write("")

# ----------------------------------------------------
# MAIN VIEWPORT BREAKDOWN (Left: Cards Grid View, Right: Control Panel)
# ----------------------------------------------------
col_cards, col_panel = st.columns(2, gap="large")

# LAYER 2: Left Column - Active Stock Grid View
with col_cards:
    st.markdown("### 📊 Active Catalog Overview")
    st.write("")
    
    if product_db:
        items_list = list(product_db.items())
        # Ek row mein do grids (cards) chalane ka loop
        for i in range(0, len(items_list), 2):
            grid_col1, grid_col2 = st.columns(2)
            
            # Card 1 render karna
            p_id, details = items_list[i]
            with grid_col1:
                theme.render_product_card(p_id, details['name'], details['category'], details['price'], details['stock'])
                st.write("")
                
            # Card 2 render karna (agar index maujood ho)
            if i + 1 < len(items_list):
                p_id, details = items_list[i+1]
                with grid_col2:
                    theme.render_product_card(p_id, details['name'], details['category'], details['price'], details['stock'])
                    st.write("")
    else:
        st.info("ℹ️ System active but database catalog contains zero records.")

# LAYER 3: Right Column - Operational Control Center (Tabs layout)
with col_panel:
    st.markdown("### 🛠️ Operation Console")
    
    tab_insert, tab_modify, tab_purge = st.tabs(["➕ Insert Product", "✏️ Modify Product", "🗑️ Purge Product"])
    
    # --- INSERT CONTROLLER TAB ---
    with tab_insert:
        with st.form("insert_form", clear_on_submit=True):
            st.markdown("<h4 style='color:#ffffff;margin-top:0;'>Create New Entry</h4>", unsafe_allow_html=True)
            c_id = st.number_input("Product Identifier (ID)", min_value=1, step=1, key="c_id")
            c_name = st.text_input("Product Title / Name", placeholder="e.g., Ultra Gaming Mouse", key="c_name")
            c_category = st.text_input("Operational Segment / Category", placeholder="e.g., Electronics", key="c_category")
            c_price = st.number_input("Wholesale Unit Price ($)", min_value=0.0, step=0.01, format="%.2f", key="c_price")
            c_stock = st.number_input("Initial Warehouse Stock Count", min_value=0, step=1, key="c_stock")
            
            if st.form_submit_button("Commit to Database", type="primary", use_container_width=True):
                if c_name.strip() and c_category.strip():
                    payload = {"name": c_name, "category": c_category, "price": c_price, "stock": c_stock}
                    res = requests.post(f"{Baseurl}/{c_id}", json=payload)
                    if res.status_code == 201:
                        st.success("🎉 Product entry added successfully!")
                        st.rerun()
                    else:
                        st.error(res.json().get("detail", "Operation Failed"))
                else:
                    st.warning("⚠️ Input fields cannot be empty.")

    # --- MODIFY CONTROLLER TAB ---
    with tab_modify:
        with st.form("modify_form"):
            st.markdown("<h4 style='color:#ffffff;margin-top:0;'>Update Existing Entry</h4>", unsafe_allow_html=True)
            u_id = st.number_input("Target Record ID Lookup", min_value=1, step=1, key="u_id")
            u_name = st.text_input("New Name Override", key="u_name")
            u_category = st.text_input("New Category Override", key="u_category")
            u_price = st.number_input("Price Override ($)", min_value=0.0, step=0.01, format="%.2f", key="u_price")
            u_stock = st.number_input("Stock Volume Override", min_value=0, step=1, key="u_stock")
            
            if st.form_submit_button("Apply Modification Layer", type="primary", use_container_width=True):
                if u_name.strip() and u_category.strip():
                    payload = {"name": u_name, "category": u_category, "price": u_price, "stock": u_stock}
                    res = requests.put(f"{Baseurl}/{u_id}", json=payload)
                    if res.status_code == 200:
                        st.success("✅ Changes deployed successfully.")
                        st.rerun()
                    else:
                        st.error(res.json().get("detail", "Product ID lookup mismatch."))
                else:
                    st.warning("⚠️ Updates require valid text fields.")

    # --- PURGE CONTROLLER TAB ---
    with tab_purge:
        with st.form("purge_form"):
            st.markdown("<h4 style='color:#ffffff;margin-top:0;'>Purge Record From Registry</h4>", unsafe_allow_html=True)
            d_id = st.number_input("Target ID to Delete", min_value=1, step=1, key="d_id")
            st.markdown("<p style='color:#ff7b72; font-size:13px; font-weight:600;'>⚠️ Warning: This operation deletes the row permanently from the database storage.</p>", unsafe_allow_html=True)
            
            if st.form_submit_button("Execute Permanent Purge", use_container_width=True):
                res = requests.delete(f"{Baseurl}/{d_id}")
                if res.status_code == 200:
                    st.success(f"💥 Row with ID {d_id} dropped completely.")
                    st.rerun()
                else:
                    st.error(res.json().get("detail", "Target identifier not located."))
