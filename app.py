
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# AUTOVAULT PRO 3.0
# Developed by Arhaan
# ==========================================

st.set_page_config(
    page_title="AutoVault Pro",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: #080b12;
    color: #f4f4f5;
}
[data-testid="stSidebar"] {
    background: #0d111b;
    border-right: 1px solid #222938;
}
.hero {
    padding: 35px;
    border-radius: 20px;
    background: linear-gradient(120deg,#151c2c,#202c42,#111722);
    border: 1px solid #303d54;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 42px;
    font-weight: 900;
    color: #f5c76b;
    margin-bottom: 5px;
}
.hero p {
    color: #c3cad7;
    font-size: 16px;
}
.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #f5c76b;
    margin: 20px 0 12px 0;
}
.vehicle-card {
    background: #111827;
    padding: 18px;
    border: 1px solid #293449;
    border-radius: 15px;
    margin-bottom: 12px;
}
.vehicle-name {
    color: #f5c76b;
    font-size: 20px;
    font-weight: 800;
}
.vehicle-info {
    color: #b7c0d0;
    font-size: 14px;
}
.small-label {
    color: #9ca8bb;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}
div.stButton > button {
    background: #e7b957;
    color: #111827;
    border: none;
    border-radius: 9px;
    font-weight: 800;
}
div.stButton > button:hover {
    background: #ffd77e;
    color: #080b12;
}
[data-testid="stMetric"] {
    background: #111827;
    border: 1px solid #293449;
    padding: 16px;
    border-radius: 12px;
}
hr {
    border-color: #273247;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- SAMPLE VEHICLE DATABASE ----------
vehicles = [
    {
        "name": "BMW 7 Series",
        "brand": "BMW",
        "type": "Car",
        "price": 18000000,
        "power": 375,
        "top_speed": 250,
        "acceleration": 5.4,
        "fuel": "Petrol",
        "seats": 5,
        "year": 2025,
        "description": "A luxury flagship sedan focused on comfort and technology.",
        "image": "https://images.unsplash.com/photo-1555215695-3004980ad54e?w=1200"
    },
    {
        "name": "Mercedes-Benz S-Class",
        "brand": "Mercedes-Benz",
        "type": "Car",
        "price": 18000000,
        "power": 362,
        "top_speed": 250,
        "acceleration": 5.1,
        "fuel": "Petrol",
        "seats": 5,
        "year": 2025,
        "description": "A premium luxury sedan with a technology-focused cabin.",
        "image": "https://images.unsplash.com/photo-1618843479313-40f8afb4b4d8?w=1200"
    },
    {
        "name": "Porsche 911 Carrera",
        "brand": "Porsche",
        "type": "Car",
        "price": 20000000,
        "power": 388,
        "top_speed": 295,
        "acceleration": 4.1,
        "fuel": "Petrol",
        "seats": 4,
        "year": 2025,
        "description": "A sports car combining performance with everyday usability.",
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=1200"
    },
    {
        "name": "Toyota Fortuner",
        "brand": "Toyota",
        "type": "Car",
        "price": 3500000,
        "power": 201,
        "top_speed": 190,
        "acceleration": 9.8,
        "fuel": "Diesel",
        "seats": 7,
        "year": 2025,
        "description": "A popular full-size SUV designed for varied road conditions.",
        "image": "https://images.unsplash.com/photo-1519641471654-76ce0107ad1b?w=1200"
    },
    {
        "name": "Tesla Model S",
        "brand": "Tesla",
        "type": "Car",
        "price": 8000000,
        "power": 670,
        "top_speed": 250,
        "acceleration": 3.2,
        "fuel": "Electric",
        "seats": 5,
        "year": 2025,
        "description": "An electric performance sedan with a minimalist interior.",
        "image": "https://images.unsplash.com/photo-1560958089-b8a1929cea89?w=1200"
    },
    {
        "name": "Kawasaki Ninja ZX-10R",
        "brand": "Kawasaki",
        "type": "Motorcycle",
        "price": 1700000,
        "power": 203,
        "top_speed": 299,
        "acceleration": 3.0,
        "fuel": "Petrol",
        "seats": 2,
        "year": 2025,
        "description": "A litre-class supersport motorcycle.",
        "image": "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=1200"
    },
    {
        "name": "BMW S 1000 RR",
        "brand": "BMW",
        "type": "Motorcycle",
        "price": 2100000,
        "power": 205,
        "top_speed": 303,
        "acceleration": 3.1,
        "fuel": "Petrol",
        "seats": 2,
        "year": 2025,
        "description": "A high-performance supersport motorcycle.",
        "image": "https://images.unsplash.com/photo-1568772585407-9361f9bf3a87?w=1200"
    },
    {
        "name": "Royal Enfield Continental GT 650",
        "brand": "Royal Enfield",
        "type": "Motorcycle",
        "price": 350000,
        "power": 47,
        "top_speed": 170,
        "acceleration": 6.5,
        "fuel": "Petrol",
        "seats": 2,
        "year": 2025,
        "description": "A retro-inspired café racer motorcycle.",
        "image": "https://images.unsplash.com/photo-1558981403-c5f9899a28bc?w=1200"
    },
    {
        "name": "KTM 390 Duke",
        "brand": "KTM",
        "type": "Motorcycle",
        "price": 300000,
        "power": 46,
        "top_speed": 170,
        "acceleration": 5.5,
        "fuel": "Petrol",
        "seats": 2,
        "year": 2025,
        "description": "A lightweight street motorcycle with sporty character.",
        "image": "https://images.unsplash.com/photo-1591637333184-19aa84b3e01f?w=1200"
    }
]

df = pd.DataFrame(vehicles)

# ---------- SESSION STATE ----------
if "garage" not in st.session_state:
    st.session_state.garage = []

if "favorites" not in st.session_state:
    st.session_state.favorites = []

# ---------- HELPERS ----------
def money(value):
    return "₹{:,.0f}".format(value)

def vehicle_card(v):
    st.markdown(f"""
    <div class="vehicle-card">
        <div class="vehicle-name">{v['name']}</div>
        <div class="vehicle-info">
            {v['brand']} · {v['type']} · {v['year']}<br><br>
            <b>Price:</b> {money(v['price'])}<br>
            <b>Power:</b> {v['power']} HP &nbsp; | &nbsp;
            <b>Top speed:</b> {v['top_speed']} km/h
        </div>
    </div>
    """, unsafe_allow_html=True)

def get_vehicle(name):
    matches = df[df["name"] == name]
    if matches.empty:
        return None
    return matches.iloc[0].to_dict()

# ---------- SIDEBAR ----------
st.sidebar.markdown("# 🏎️ AutoVault")
st.sidebar.caption("THE AUTOMOTIVE DISCOVERY PLATFORM")
st.sidebar.divider()

pages = [
    "Home",
    "Explore Cars",
    "Explore Motorcycles",
    "Vehicle Details",
    "Compare Vehicles",
    "My Garage",
    "Budget Finder",
    "EMI Calculator",
    "Performance Analytics",
    "Auto Quiz",
    "About"
]

page = st.sidebar.selectbox("NAVIGATION", pages)

st.sidebar.divider()
st.sidebar.markdown("### Your AutoVault")
st.sidebar.metric("Garage Vehicles", len(st.session_state.garage))
st.sidebar.metric("Favorites", len(st.session_state.favorites))
st.sidebar.caption("Version 3.0 · Developed by Arhaan")

# ---------- HOME ----------
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>AUTOVAULT PRO</h1>
        <p>Explore machines. Compare performance. Discover your next drive.</p>
        <p>Cars • Motorcycles • Specifications • Automotive Insights</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Dashboard Overview</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Vehicles", len(df))
    c2.metric("Car Models", len(df[df["type"] == "Car"]))
    c3.metric("Motorcycles", len(df[df["type"] == "Motorcycle"]))
    c4.metric("Brands", df["brand"].nunique())

    st.markdown('<div class="section-title">Featured Vehicles</div>',
                unsafe_allow_html=True)

    featured = [
        "BMW 7 Series",
        "Porsche 911 Carrera",
        "BMW S 1000 RR"
    ]

    cols = st.columns(3)
    for col, name in zip(cols, featured):
        v = get_vehicle(name)
        with col:
            st.image(v["image"], use_container_width=True)
            vehicle_card(v)
            if st.button("Add to Garage", key="home_" + name):
                if name not in st.session_state.garage:
                    st.session_state.garage.append(name)
                    st.success("Added to your garage!")

    st.markdown('<div class="section-title">Explore AutoVault</div>',
                unsafe_allow_html=True)
    st.write("Use the navigation menu to explore vehicles, compare specifications, calculate EMIs and discover automotive facts.")

# ---------- EXPLORE CARS / MOTORCYCLES ----------
elif page in ["Explore Cars", "Explore Motorcycles"]:

    vehicle_type = "Car" if page == "Explore Cars" else "Motorcycle"

    st.title("🚘 " + page)
    st.caption("Search and filter the vehicle collection.")

    data = df[df["type"] == vehicle_type].copy()

    col1, col2, col3 = st.columns(3)

    with col1:
        search = st.text_input("Search vehicle or brand")

    with col2:
        brands = ["All"] + sorted(data["brand"].unique().tolist())
        brand = st.selectbox("Brand", brands)

    with col3:
        max_price = int(data["price"].max())
        budget = st.slider(
            "Maximum budget (₹)",
            min_value=0,
            max_value=max_price,
            value=max_price,
            step=50000
        )

    if search:
        data = data[
            data["name"].str.contains(search, case=False) |
            data["brand"].str.contains(search, case=False)
        ]

    if brand != "All":
        data = data[data["brand"] == brand]

    data = data[data["price"] <= budget]

    st.write(f"**{len(data)} vehicles found**")

    if data.empty:
        st.info("No vehicles match these filters.")
    else:
        for _, v in data.iterrows():
            col1, col2 = st.columns([1, 2])
            with col1:
                st.image(v["image"], use_container_width=True)
            with col2:
                vehicle_card(v)
                b1, b2 = st.columns(2)
                with b1:
                    if st.button("Add to Garage", key="garage_" + v["name"]):
                        if v["name"] not in st.session_state.garage:
                            st.session_state.garage.append(v["name"])
                            st.success("Added to garage!")
                        else:
                            st.info("Already in your garage.")
                with b2:
                    if st.button("Add Favorite", key="fav_" + v["name"]):
                        if v["name"] not in st.session_state.favorites:
                            st.session_state.favorites.append(v["name"])
                            st.success("Added to favorites!")

# ---------- VEHICLE DETAILS ----------
elif page == "Vehicle Details":

    st.title("🔍 Vehicle Details")

    name = st.selectbox("Select a vehicle", df["name"].tolist())
    v = get_vehicle(name)

    st.image(v["image"], use_container_width=True)
    st.markdown(f"## {v['name']}")
    st.write(v["description"])

    st.metric("Estimated sample price", money(v["price"]))

    c1, c2, c3 = st.columns(3)
    c1.metric("Power", f"{v['power']} HP")
    c2.metric("Top Speed", f"{v['top_speed']} km/h")
    c3.metric("Acceleration", f"{v['acceleration']} sec")

    st.divider()

    details = {
        "Brand": v["brand"],
        "Vehicle Type": v["type"],
        "Model Year": v["year"],
        "Fuel Type": v["fuel"],
        "Seats": v["seats"],
        "Power": str(v["power"]) + " HP",
        "Top Speed": str(v["top_speed"]) + " km/h",
        "0–100 km/h": str(v["acceleration"]) + " seconds"
    }

    st.table(pd.DataFrame(details.items(), columns=["Specification", "Value"]))

    if st.button("Add this vehicle to Garage"):
        if name not in st.session_state.garage:
            st.session_state.garage.append(name)
            st.success("Vehicle added!")
        else:
            st.info("This vehicle is already in your garage.")

# ---------- COMPARE ----------
elif page == "Compare Vehicles":

    st.title("⚖️ Compare Vehicles")
    st.caption("Compare specifications side by side.")

    selected = st.multiselect(
        "Choose 2 or 3 vehicles",
        df["name"].tolist(),
        max_selections=3
    )

    if len(selected) >= 2:

        comparison = df[df["name"].isin(selected)].copy()

        st.dataframe(
            comparison[
                ["name", "brand", "type", "price", "power",
                 "top_speed", "acceleration", "fuel", "seats"]
            ].set_index("name"),
            use_container_width=True
        )

        chart_data = comparison[["name", "power"]]
        fig = px.bar(
            chart_data,
            x="name",
            y="power",
            title="Power Comparison",
            text="power"
        )
        st.plotly_chart(fig, use_container_width=True)

        price_chart = px.bar(
            comparison,
            x="name",
            y="price",
            title="Price Comparison"
        )
        st.plotly_chart(price_chart, use_container_width=True)

    else:
        st.info("Select at least two vehicles to compare.")

# ---------- GARAGE ----------
elif page == "My Garage":

    st.title("🏁 My Garage")
    st.caption("Your personal vehicle collection.")

    if not st.session_state.garage:
        st.info("Your garage is empty. Add vehicles from Explore.")
    else:
        for name in st.session_state.garage:
            v = get_vehicle(name)
            if v:
                vehicle_card(v)
                if st.button("Remove " + name, key="remove_" + name):
                    st.session_state.garage.remove(name)
                    st.rerun()

    st.divider()
    st.subheader("Your Favorites")

    if not st.session_state.favorites:
        st.info("No favorites saved yet.")
    else:
        for name in st.session_state.favorites:
            st.write("⭐ " + name)

# ---------- BUDGET FINDER ----------
elif page == "Budget Finder":

    st.title("💰 Budget Finder")
    st.write("Find vehicles within your selected budget.")

    budget = st.number_input(
        "Enter your maximum budget (₹)",
        min_value=0,
        value=2000000,
        step=100000
    )

    vehicle_type = st.selectbox(
        "Vehicle category",
        ["All", "Car", "Motorcycle"]
    )

    result = df[df["price"] <= budget]

    if vehicle_type != "All":
        result = result[result["type"] == vehicle_type]

    result = result.sort_values("price")

    st.write(f"**{len(result)} matching vehicles**")

    if result.empty:
        st.warning("No matching vehicles in this sample database.")
    else:
        for _, v in result.iterrows():
            vehicle_card(v)

# ---------- EMI CALCULATOR ----------
elif page == "EMI Calculator":

    st.title("🧮 Vehicle EMI Calculator")
    st.caption("Estimate a monthly loan payment.")

    col1, col2 = st.columns(2)

    with col1:
        price = st.number_input(
            "Vehicle price (₹)",
            min_value=10000,
            value=1500000,
            step=50000
        )

        down_payment = st.number_input(
            "Down payment (₹)",
            min_value=0,
            value=300000,
            step=10000
        )

    with col2:
        annual_rate = st.number_input(
            "Annual interest rate (%)",
            min_value=0.0,
            value=9.0,
            step=0.5
        )

        years = st.number_input(
            "Loan duration (years)",
            min_value=1,
            max_value=10,
            value=5
        )

    loan = max(price - down_payment, 0)
    months = int(years * 12)
    monthly_rate = annual_rate / 1200

    if loan == 0:
        emi = 0
    elif monthly_rate == 0:
        emi = loan / months
    else:
        emi = (
            loan * monthly_rate *
            (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

    total_payment = emi * months
    total_interest = total_payment - loan

    st.divider()

    c1, c2, c3 = st.columns(3)
    c1.metric("Monthly EMI", money(emi))
    c2.metric("Total Interest", money(total_interest))
    c3.metric("Total Loan Payment", money(total_payment))

    st.caption("This is an estimate. Actual loan terms and fees may differ.")

# ---------- PERFORMANCE ANALYTICS ----------
elif page == "Performance Analytics":

    st.title("📊 Performance Analytics")
    st.caption("Explore the sample vehicle database.")

    c1, c2 = st.columns(2)

    with c1:
        fig = px.bar(
            df,
            x="name",
            y="power",
            color="type",
            title="Power by Vehicle"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.scatter(
            df,
            x="price",
            y="power",
            color="type",
            hover_name="name",
            title="Price vs Power"
        )
        st.plotly_chart(fig, use_container_width=True)

    fig = px.pie(
        df,
        names="type",
        title="Vehicle Category Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Vehicle Database")
    st.dataframe(df, use_container_width=True)

# ---------- QUIZ ----------
elif page == "Auto Quiz":

    st.title("🧠 AutoVault Knowledge Quiz")

    questions = [
        {
            "q": "Which company makes the 911?",
            "options": ["BMW", "Porsche", "Toyota", "KTM"],
            "answer": "Porsche"
        },
        {
            "q": "Which of these is an electric car brand?",
            "options": ["Tesla", "Kawasaki", "Royal Enfield", "KTM"],
            "answer": "Tesla"
        },
        {
            "q": "BMW is headquartered in which country?",
            "options": ["Japan", "Germany", "India", "Italy"],
            "answer": "Germany"
        },
        {
            "q": "Which company makes the Ninja ZX-10R?",
            "options": ["BMW", "KTM", "Kawasaki", "Toyota"],
            "answer": "Kawasaki"
        },
        {
            "q": "Which vehicle type is the Continental GT 650?",
            "options": ["SUV", "Sedan", "Motorcycle", "Truck"],
            "answer": "Motorcycle"
        }
    ]

    with st.form("quiz_form"):
        answers = []
        for i, q in enumerate(questions):
            st.markdown(f"**{i+1}. {q['q']}**")
            answers.append(
                st.radio(
                    "Choose your answer",
                    q["options"],
                    key=f"quiz_{i}"
                )
            )

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        score = sum(
            answers[i] == questions[i]["answer"]
            for i in range(len(questions))
        )

        st.success(f"You scored {score} out of {len(questions)}!")

        if score == len(questions):
            st.balloons()
            st.write("Excellent automotive knowledge!")
        elif score >= 3:
            st.write("Great effort! Keep learning.")
        else:
            st.write("Keep exploring AutoVault and try again.")

# ---------- ABOUT ----------
elif page == "About":

    st.title("About AutoVault Pro")

    st.markdown("""
    <div class="hero">
        <h1>AUTOVAULT PRO 3.0</h1>
        <p>Your automotive discovery and comparison platform.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Features")
    st.markdown("""
    - Explore cars and motorcycles.
    - Search and filter vehicles.
    - View vehicle specifications.
    - Compare multiple vehicles.
    - Create a personal garage.
    - Save favorite vehicles.
    - Find vehicles by budget.
    - Estimate monthly loan payments.
    - Explore performance analytics.
    - Test your automotive knowledge.
    """)

    st.subheader("Developer")
    st.write("Created and developed by Arhaan.")
    st.write("Built using Python, Streamlit, Pandas and Plotly.")

# ---------- FOOTER ----------
st.divider()
st.markdown(
    "<center style='color:#8994a7;'>"
    "AUTOVAULT PRO 3.0 · Developed by Arhaan"
    "</center>",
    unsafe_allow_html=True
)
