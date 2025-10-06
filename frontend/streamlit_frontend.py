import streamlit as st
import requests

# =============================
# CONFIG
# =============================
API_BASE = "http://127.0.0.1:8000"  # Change to your FastAPI backend URL
st.set_page_config(page_title="AgentOpiah", layout="wide")

# =============================
# SESSION STATE
# =============================
if "auth" not in st.session_state:
    st.session_state.auth = None
    st.session_state.user_type = None
    st.session_state.user_id = None
    st.session_state.username = None

# =============================
# UTILITY FUNCTIONS
# =============================
def safe_post(endpoint, data):
    """POST request with error handling"""
    try:
        res = requests.post(f"{API_BASE}{endpoint}", json=data)
        try:
            return res.json(), res.status_code
        except:
            return {"detail": "Invalid response from server"}, res.status_code
    except Exception as e:
        return {"detail": str(e)}, 500


def safe_get(endpoint):
    """GET request with error handling"""
    try:
        res = requests.get(f"{API_BASE}{endpoint}")
        try:
            return res.json(), res.status_code
        except:
            return {"detail": "Invalid response from server"}, res.status_code
    except Exception as e:
        return {"detail": str(e)}, 500


# =============================
# SIDEBAR MENU
# =============================
st.sidebar.title("AgentOpiah")
menu = st.sidebar.radio("Menu", ["Login", "Register Buyer", "Register Seller", "AI Agents"])

# =============================
# LOGIN
# =============================
if menu == "Login":
    st.header("🔑 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        data, status = safe_post("/login", {"username": username, "password": password})
        if status == 200:
            st.success(data.get("message", "Login successful"))
            st.session_state.auth = True
            st.session_state.user_type = "buyer" if "buyer" in data.get("message", "").lower() else "seller"
            st.session_state.user_id = data.get("id")
            st.session_state.username = data.get("username")
        else:
            st.error(data.get("detail", "Login failed"))

# =============================
# REGISTER BUYER
# =============================
elif menu == "Register Buyer":
    st.header("🛒 Register as Buyer")
    username = st.text_input("Username")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register Buyer"):
        data, status = safe_post("/register/buyer", {
            "username": username,
            "name": name,
            "email": email,
            "password": password
        })
        if status == 200:
            st.success("Buyer registered successfully!")
        else:
            st.error(data.get("detail", "Error registering buyer."))

# =============================
# REGISTER SELLER
# =============================
elif menu == "Register Seller":
    st.header("🏗 Register as Seller")
    username = st.text_input("Username")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register Seller"):
        data, status = safe_post("/register/seller", {
            "username": username,
            "name": name,
            "email": email,
            "password": password
        })
        if status == 200:
            st.success("Seller registered successfully!")
        else:
            st.error(data.get("detail", "Error registering seller."))

# =============================
# AI AGENTS SECTION
# =============================
elif menu == "AI Agents":
    st.header("🤖 AI Agents Marketplace")

    if not st.session_state.auth:
        st.warning("Please login first to view or interact with AI Agents.")
    else:
        st.write(f"Logged in as **{st.session_state.user_type}** (Username: {st.session_state.username})")

        # -------------------------------------
        # SELLER UPLOAD FORM
        # -------------------------------------
        if st.session_state.user_type == "seller":
            st.subheader("📤 Upload a New AI Agent")

            title = st.text_input("Agent Title")
            description = st.text_area("Description")
            category = st.selectbox(
                "Category",
                ["NLP", "Computer Vision", "Generative AI", "Data Processing", "Other"]
            )
            price = st.number_input("Price", min_value=0.0, step=0.1)
            currency = st.text_input("Currency (e.g., INR, USD)", "INR")
            download_link = st.text_input("Download Link (URL)")
            thumbnail_url = st.text_input("Thumbnail Image URL")
            demo_image = st.text_input("Demo Image URL (optional)")
            documentation_url = st.text_input("Documentation URL (optional)")

            if st.button("Upload AI Agent"):
                payload = {
                    "seller_id": st.session_state.user_id,
                    "title": title,
                    "description": description,
                    "category": category,
                    "price": price,
                    "currency": currency,
                    "download_link": download_link,
                    "thumbnail_url": thumbnail_url,
                    "demo_image": demo_image,
                    "documentation_url": documentation_url
                }
                data, status = safe_post("/upload_agent/", payload)
                if status == 201:
                    st.success("✅ AI Agent uploaded successfully!")
                else:
                    st.error(data.get("detail", "Error uploading AI agent."))

            st.markdown("---")

        # -------------------------------------
        # DISPLAY ALL AI AGENTS
        # -------------------------------------
        agents, status = safe_get("/agents")

        if status == 200:
            if isinstance(agents, list) and agents:
                for agent in agents:
                    with st.container():
                        st.write(agent.get("thumbnail_url", ""))
                        st.subheader(agent.get("title", "No Title"))
                        st.write(agent.get("description", "No Description"))
                        st.write(f"**Category:** {agent.get('category', 'N/A')}")
                        st.write(f"💰 {agent.get('price', 0)} {agent.get('currency', '')}")
                        st.write(f"👨‍💻 Seller ID: {agent.get('seller_id', '')}")

                        if st.session_state.user_type == "buyer":
                            if st.button(f"Buy '{agent.get('title')}'", key=f"buy_{agent['agent_id']}"):
                                order_payload = {
                                    "buyer_id": st.session_state.user_id,
                                    "seller_id": agent.get("seller_id"),
                                    "agent_id": agent.get("agent_id"),
                                    "price": agent.get("price"),
                                    "currency": agent.get("currency"),
                                    "payment_method": "upi"
                                }
                                res, code = safe_post("/order", order_payload)
                                if code == 201:
                                    st.success(f"✅ You bought {agent.get('title')} successfully!")
                                else:
                                    st.error(res.get("detail", "Error placing order."))

                        st.markdown("---")
            else:
                st.info("No AI Agents available yet.")
        else:
            st.error(agents.get("detail", "Failed to fetch AI Agents."))
