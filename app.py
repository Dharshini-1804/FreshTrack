
import streamlit as st
import pandas as pd
from datetime import date

from src.notifications import generate_expiry_notifications
from src.prediction import predict_waste_risk

from src.database import (
    create_database,
    add_food,
    get_all_food,
    delete_food,
    save_notification,
    get_notification_history
)


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="FreshTrack",
    page_icon="🥗",
    layout="wide"
)

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: #ffffff;
    border-radius: 14px;
    padding: 18px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

[data-testid="stMetricLabel"] {
    color: #475569;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #166534;
}

section[data-testid="stSidebar"] {
    background-color: #f0fdf4;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# DATABASE AND INVENTORY
# ---------------------------------

create_database()

today = date.today()
records = get_all_food()

inventory_data = []

for item in records:

    food_id, food_name, quantity, purchase_date, expiry_date = item

    expiry = date.fromisoformat(expiry_date)
    days_left = (expiry - today).days

    if days_left < 0:
        status = "Expired"
    elif days_left == 0:
        status = "Expires Today"
    elif days_left <= 3:
        status = "Expiring Soon"
    else:
        status = "Fresh"

    inventory_data.append({
        "ID": food_id,
        "Food Name": food_name,
        "Quantity": quantity,
        "Purchase Date": purchase_date,
        "Expiry Date": expiry_date,
        "Days Left": days_left,
        "Status": status
    })

inventory_df = pd.DataFrame(inventory_data)


# ---------------------------------
# NOTIFICATIONS
# ---------------------------------

notifications = generate_expiry_notifications(records)

for notification in notifications:

    save_notification(
        notification["id"],
        notification["food"],
        notification["message"],
        notification["type"]
    )


# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("🥗 FreshTrack")
st.sidebar.caption("Smart Food Management")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Food Inventory",
        "Notifications",
        "AI Prediction"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Reduce Food Waste • Save Food")


# =================================
# DASHBOARD
# =================================

if page == "Dashboard":

    st.title("🥗 FreshTrack")
    st.caption("AI-powered Food Inventory and Waste Reduction System")

    total_items = len(records)
    total_quantity = sum(item[2] for item in records)

    if not inventory_df.empty:

        expired = int((inventory_df["Status"] == "Expired").sum())
        expires_today = int((inventory_df["Status"] == "Expires Today").sum())
        expiring_soon = int((inventory_df["Status"] == "Expiring Soon").sum())
        fresh = int((inventory_df["Status"] == "Fresh").sum())

    else:
        expired = 0
        expires_today = 0
        expiring_soon = 0
        fresh = 0

    # COLORFUL SUMMARY CARDS

    st.subheader("Inventory Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            '<div style="background:#dcfce7;padding:16px;border-radius:14px;">'
            '<div style="color:#166534;font-size:14px;font-weight:600;">TOTAL ITEMS</div>'
            f'<div style="color:#14532d;font-size:32px;font-weight:700;">{total_items}</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div style="background:#fee2e2;padding:16px;border-radius:14px;">'
            '<div style="color:#991b1b;font-size:14px;font-weight:600;">EXPIRED</div>'
            f'<div style="color:#7f1d1d;font-size:32px;font-weight:700;">{expired}</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div style="background:#ffedd5;padding:16px;border-radius:14px;">'
            '<div style="color:#9a3412;font-size:14px;font-weight:600;">EXPIRING SOON</div>'
            f'<div style="color:#7c2d12;font-size:32px;font-weight:700;">{expires_today + expiring_soon}</div>'
            '</div>',
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            '<div style="background:#dbeafe;padding:16px;border-radius:14px;">'
            '<div style="color:#1e40af;font-size:14px;font-weight:600;">FRESH ITEMS</div>'
            f'<div style="color:#1e3a8a;font-size:32px;font-weight:700;">{fresh}</div>'
            '</div>',
            unsafe_allow_html=True
        )

    st.write("")

    # QUANTITY SUMMARY

    st.info(f"📦 Total food quantity tracked: **{total_quantity}**")

    st.divider()

    # ITEMS NEEDING ATTENTION

    st.subheader("⚠️ Items Needing Attention")

    if not inventory_df.empty:

        attention_items = inventory_df[
            inventory_df["Days Left"] <= 3
        ].sort_values("Days Left")

        if not attention_items.empty:

            for _, item in attention_items.iterrows():

                if item["Days Left"] < 0:
                    st.error(f"🔴 {item['Food Name']} has expired!")

                elif item["Days Left"] == 0:
                    st.warning(f"🟠 {item['Food Name']} expires today.")

                else:
                    st.warning(
                        f"🟡 {item['Food Name']} expires in "
                        f"{item['Days Left']} day(s)."
                    )

        else:
            st.success("🎉 No food items need immediate attention!")

    else:
        st.info("Add food items to see your inventory overview.")


# =================================
# FOOD INVENTORY
# =================================

elif page == "Food Inventory":

    st.title("📦 Food Inventory")

    with st.expander("➕ Add Food", expanded=True):

        with st.form("add_food_form"):

            food_name = st.text_input("Food Name")

            quantity = st.number_input(
                "Quantity",
                min_value=1,
                step=1
            )

            purchase_date = st.date_input(
                "Purchase Date",
                value=today
            )

            expiry_date = st.date_input(
                "Expiry Date",
                value=today
            )

            submitted = st.form_submit_button("Add Food")

            if submitted:

                if not food_name.strip():
                    st.error("Please enter a food name.")

                elif expiry_date < purchase_date:
                    st.error("Expiry date cannot be before purchase date.")

                else:

                    add_food(
                        food_name.strip(),
                        int(quantity),
                        purchase_date.isoformat(),
                        expiry_date.isoformat()
                    )

                    st.success("Food added successfully!")
                    st.rerun()

    st.divider()
    st.subheader("All Food Items")

    if not inventory_df.empty:

        st.dataframe(
            inventory_df,
            width="stretch",
            hide_index=True
        )

        st.subheader("🗑️ Delete Food")

        food_options = {
            f"{item[1]} (ID: {item[0]})": item[0]
            for item in records
        }

        selected_food = st.selectbox(
            "Select food item",
            list(food_options.keys())
        )

        if st.button("Delete Selected Food"):

            delete_food(food_options[selected_food])

            st.success("Food deleted successfully!")
            st.rerun()

    else:
        st.info("No food items added yet.")


# =================================
# NOTIFICATIONS
# =================================

elif page == "Notifications":

    st.title("🔔 Notifications")

    st.subheader("Active Alerts")

    if notifications:

        st.metric("Total Active Alerts", len(notifications))

        for notification in notifications:

            if notification["type"] == "error":
                st.error(notification["message"])
            else:
                st.warning(notification["message"])

    else:
        st.success("No active expiry alerts.")

    st.divider()

    st.subheader("📜 Notification History")

    history = get_notification_history()

    if history:

        history_df = pd.DataFrame(
            history,
            columns=[
                "Food Name",
                "Message",
                "Notification Type",
                "Notification Date"
            ]
        )

        st.dataframe(
            history_df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No notification history available.")


# =================================
# AI PREDICTION
# =================================

elif page == "AI Prediction":

    st.title("🤖 AI Food Waste Prediction")

    st.write(
        "Estimate food-waste risk using the trained ML model."
    )

    categories = [
        "beverage", "cereal", "dairy", "fruit", "grain",
        "meat_and_eggs", "pantry", "prepared_food",
        "snack", "vegetable"
    ]

    commodities = [
        "bacon", "bag snacks", "baked bread/buns/rolls",
        "baked sweet goods", "baking mixes", "beef", "bread",
        "breakfast sausage/sandwiches", "candy - checklane",
        "candy - packaged", "canned juices", "cheese", "cheeses",
        "chicken", "coffee", "cold cereal", "condiments/sauces",
        "convenient brkfst/whlsm snacks", "cookies", "cookies/cones",
        "crackers/misc bkd fd", "deli meats", "dinner mxs:dry",
        "dry bn/veg/potato/rice", "dry noodles/pasta", "eggs",
        "fluid milk products", "frozen pizza", "fruit - shelf stable",
        "frzn breakfast foods", "frzn fruits",
        "frzn meat/meat dinners", "frzn vegetable/veg dsh",
        "grapes", "hot cereal", "ice cream/milk/sherbts",
        "lunchmeat", "meat - shelf stable", "milk by-products",
        "onions", "organics fruit & vegetables", "pasta sauce",
        "pickle/relish/pkld veg", "pnt btr/jelly/jams",
        "potatoes", "prepared food", "refrgratd juices/drnks",
        "sald drsng/sndwch sprd", "seafood - frozen",
        "soft drinks", "soup", "spices & extracts",
        "sugars/sweetners", "tomatoes", "tropical fruit",
        "vegetables - all others", "vegetables - shelf stable",
        "vegetables salad", "yogurt"
    ]

    with st.form("ai_prediction_form"):

        commodity = st.selectbox(
            "Food Commodity",
            commodities
        )

        category = st.selectbox(
            "Food Category",
            categories
        )

        sales_value = st.number_input(
            "Food Price",
            min_value=0.0,
            value=2.0,
            step=0.5
        )

        shelf_life = st.number_input(
            "Estimated Shelf Life (Days)",
            min_value=1.0,
            max_value=180.0,
            value=7.0
        )

        predict_button = st.form_submit_button(
            "Predict Food Waste Risk"
        )

    if predict_button:

        food_details = {
            "COMMODITY_DESC": commodity,
            "final_category": category,
            "SALES_VALUE": sales_value,
            "DAY": 389,
            "estimated_shelf_life": shelf_life,
            "purchase_frequency": 1061,
            "average_spending_per_item": 1.69,
            "category_purchase_frequency": 132,
            "unique_category_count": 10,
            "purchase_interval": 0,
            "average_purchase_interval": 0.602
        }

        try:

            result = predict_waste_risk(food_details)

            st.divider()
            st.subheader("Prediction Result")

            st.metric("Estimated Risk", result["risk"])

            st.metric(
                "Model Confidence",
                f'{result["confidence"]}%'
            )

            st.caption(
                "Experimental dataset-based estimate. "
                "This is not a guarantee of actual food waste."
            )

        except Exception as error:

            st.error(f"Prediction failed: {error}")
