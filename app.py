import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Chicken Business Calculator", page_icon="🐔")

st.title("🐔 Chicken Business Calculator")

# --- Functions (The Math) ---
def calculate_cost(quantity, price):
    return quantity * price

def total_feed_calculator(starter, grower, finisher):
    return starter + grower + finisher

def total_investment_calculator(feed, chicks, vaccines):
    return feed + chicks + vaccines

def net_income_calculator(revenue, investment):
    return revenue - investment

# --- THE CALCULATOR FORM ---
# We use st.form to group everything. The button is automatically added at the end.
with st.form("calculator_form"):
    
    # Section 1: Feed Costs
    st.header("1. Feed Costs")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Quantities")
        starter_qty = st.number_input("Starter Bags", min_value=0.0, step=1.0)
        grower_qty = st.number_input("Grower Bags", min_value=0.0, step=1.0)
        finisher_qty = st.number_input("Finisher Bags", min_value=0.0, step=1.0)
    
    with col2:
        st.subheader("Prices (ZMW)")
        starter_price = st.number_input("Price per Starter Bag", min_value=0.0, step=10.0)
        grower_price = st.number_input("Price per Grower Bag", min_value=0.0, step=10.0)
        finisher_price = st.number_input("Price per Finisher Bag", min_value=0.0, step=10.0)

    st.markdown("---")

    # Section 2: Stock & Health
    st.header("2. Stock & Health")
    col3, col4 = st.columns(2)
    
    with col3:
        chicks_qty = st.number_input("Number of Chicks Buying", min_value=0.0, step=10.0)
        vaccines_cost = st.number_input("Total Cost of Vaccines", min_value=0.0, step=10.0)
    
    with col4:
        chicks_price = st.number_input("Price per Chick", min_value=0.0, step=1.0)

    st.markdown("---")

    # Section 3: Sales
    st.header("3. Sales Projections")
    selling_price = st.number_input("Selling Price per Chicken", min_value=0.0, step=5.0)

    st.markdown("###") # Adds some spacing

    # --- THE BUTTON IS HERE ---
    # This creates the button inside the form
    submitted = st.form_submit_button("Calculate Business Plan", type="primary")

# --- RESULTS SECTION ---
# This part only runs AFTER you click the button
if submitted:
    
    # 1. Calculate Individual Costs
    cost_starter = calculate_cost(starter_qty, starter_price)
    cost_grower = calculate_cost(grower_qty, grower_price)
    cost_finisher = calculate_cost(finisher_qty, finisher_price)
    
    # 2. Calculate Totals
    total_feed = total_feed_calculator(cost_starter, cost_grower, cost_finisher)
    total_chicks = calculate_cost(chicks_qty, chicks_price)
    total_investment = total_investment_calculator(total_feed, total_chicks, vaccines_cost)
    
    # 3. Calculate Revenue & Profit
    total_revenue = selling_price * chicks_qty
    net_income = net_income_calculator(total_revenue, total_investment)
    
    if total_revenue > 0:
        profit_margin = (net_income / total_revenue) * 100
    else:
        profit_margin = 0

    # 4. Display Dashboard
    st.divider() # Adds a nice separator line
    st.subheader("Financial Results")
    
    # Metrics Row
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Investment", f"ZMW {total_investment:,.2f}")
    m2.metric("Total Revenue", f"ZMW {total_revenue:,.2f}")
    m3.metric("Net Income", f"ZMW {net_income:,.2f}")

    # Profit Margin Alert
    if profit_margin > 0:
        st.success(f"✅ Profit Margin: **{profit_margin:.2f}%**")
    elif profit_margin < 0:
        st.error(f"⚠️ Profit Margin: **{profit_margin:.2f}%** (Loss)")
    else:
        st.warning("Break Even Point")