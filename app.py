"""
NutriCalcl - Capstone Project
A Streamlit web app that analyzes daily diet nutrition against RDA standards
by age and gender, and suggests nutrients that may be lacking.
Uses USDA FoodData Central API for food nutrition data.
"""

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data.rda_data import get_rda, get_age_group, NUTRIENT_MAP, FOOD_SUGGESTIONS

# ---------- Page Config ----------
st.set_page_config(
    page_title="NutriCalcl",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
    .main-header {
        font-size: 2.4rem;
        font-weight: 700;
        color: #1B5E20;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        text-align: center;
        color: #546E7A;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background: #E8F5E9;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #43A047;
    }
    .deficiency {
        background: #FFEBEE;
        padding: 0.8rem;
        border-radius: 8px;
        border-left: 4px solid #E53935;
        margin-bottom: 0.5rem;
    }
    .ok-nutrient {
        background: #E8F5E9;
        padding: 0.6rem;
        border-radius: 8px;
        border-left: 4px solid #43A047;
        margin-bottom: 0.4rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- API Helpers ----------
# USDA FoodData Central - free key from https://fdc.nal.usda.gov/api-key-signup.html
# DEMO_KEY works for light testing (very limited rate). For Streamlit Cloud put your key in Secrets.
API_BASE = "https://api.nal.usda.gov/fdc/v1"


def get_api_key() -> str:
    """Prefer Streamlit secrets, fall back to DEMO_KEY for local/demo use."""
    try:
        key = st.secrets.get("USDA_API_KEY", None)
        if key:
            return key
    except Exception:
        pass
    return "DEMO_KEY"


def search_foods(query: str, page_size: int = 10) -> list:
    """Search USDA FoodData Central for foods matching query."""
    if not query or len(query.strip()) < 2:
        return []
    url = f"{API_BASE}/foods/search"
    params = {
        "api_key": get_api_key(),
        "query": query.strip(),
        "pageSize": page_size,
        "dataType": ["Foundation", "SR Legacy", "Survey (FNDDS)"],
    }
    try:
        resp = requests.get(url, params=params, timeout=12)
        if resp.status_code == 200:
            data = resp.json()
            return data.get("foods", [])
        elif resp.status_code == 403 or resp.status_code == 429:
            st.warning("API rate limit or key issue. Using DEMO_KEY has strict limits. "
                       "Get a free key at https://fdc.nal.usda.gov/api-key-signup.html "
                       "and add it as USDA_API_KEY in Streamlit Secrets.")
            return []
        else:
            st.error(f"API error: {resp.status_code}")
            return []
    except requests.RequestException as e:
        st.error(f"Network error contacting USDA API: {e}")
        return []


def extract_nutrients(food: dict, amount_g: float = 100.0) -> dict:
    """
    Extract and scale nutrients from a USDA food object.
    USDA values are usually per 100 g (or as reported). We scale by amount_g / 100.
    """
    result = {k: 0.0 for k in NUTRIENT_MAP.values()}
    nutrients = food.get("foodNutrients", [])
    scale = amount_g / 100.0

    for n in nutrients:
        # Two possible shapes depending on endpoint
        name = n.get("nutrientName") or (n.get("nutrient", {}) or {}).get("name", "")
        value = n.get("value")
        if value is None:
            value = n.get("amount")
        if name in NUTRIENT_MAP and value is not None:
            key = NUTRIENT_MAP[name]
            result[key] = round(float(value) * scale, 2)
    return result


# ---------- Session State ----------
if "diet_items" not in st.session_state:
    st.session_state.diet_items = []  # list of dicts: name, fdcId, amount_g, nutrients


def add_food_to_diet(food: dict, amount_g: float):
    nutrients = extract_nutrients(food, amount_g)
    description = food.get("description", "Unknown food")
    # Prefer brand + description if available
    brand = food.get("brandOwner") or food.get("brandName") or ""
    display = f"{description}" + (f" ({brand})" if brand else "")
    st.session_state.diet_items.append({
        "name": display,
        "fdcId": food.get("fdcId"),
        "amount_g": amount_g,
        "nutrients": nutrients,
    })


def remove_food(index: int):
    if 0 <= index < len(st.session_state.diet_items):
        st.session_state.diet_items.pop(index)


def clear_diet():
    st.session_state.diet_items = []


# ---------- Sidebar: User Profile ----------
st.sidebar.title("👤 Your Profile")
age = st.sidebar.number_input("Age (years)", min_value=1, max_value=100, value=18, step=1)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
st.sidebar.caption("RDA targets are based on age group & gender (NIH / DRI data).")

rda = get_rda(age, gender)

st.sidebar.markdown("---")
st.sidebar.subheader("About this app")
st.sidebar.info(
    "Enter the foods you ate today (with approximate weights in grams). "
    "The app fetches nutrition data from the **USDA FoodData Central** API, "
    "totals your intake, compares it with Recommended Dietary Allowances, "
    "and highlights nutrients you may be low on."
)
st.sidebar.markdown(
    "[Get free USDA API key](https://fdc.nal.usda.gov/api-key-signup.html)  \n"
    "Add it as `USDA_API_KEY` in Streamlit Cloud Secrets for better rate limits."
)

# ---------- Main Header ----------
st.markdown('<p class="main-header">🥗 NutriCalcl</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Analyze your daily diet • Compare with age & gender standards • Find nutrient gaps</p>',
    unsafe_allow_html=True,
)

# ---------- Tabs ----------
tab1, tab2, tab3 = st.tabs(["🍽️ Build Your Diet", "📊 Nutrition Report", "ℹ️ How it works"])

# ===== TAB 1: Build Diet =====
with tab1:
    st.subheader("Search & Add Foods")
    col_search, col_amt = st.columns([3, 1])
    with col_search:
        query = st.text_input("Search food (e.g. banana, chicken breast, yogurt, rice)", key="food_query")
    with col_amt:
        amount = st.number_input("Amount (g)", min_value=1.0, max_value=2000.0, value=100.0, step=10.0)

    if st.button("🔍 Search", type="primary"):
        with st.spinner("Searching USDA database..."):
            results = search_foods(query)
            st.session_state.search_results = results

    results = st.session_state.get("search_results", [])
    if results:
        st.write(f"Found **{len(results)}** results. Select one to add:")
        for i, food in enumerate(results):
            desc = food.get("description", "Unknown")
            brand = food.get("brandOwner") or food.get("brandName") or ""
            data_type = food.get("dataType", "")
            label = f"{desc}" + (f" — {brand}" if brand else "") + f"  [{data_type}]"
            c1, c2 = st.columns([5, 1])
            with c1:
                st.write(label)
            with c2:
                if st.button("Add", key=f"add_{i}"):
                    add_food_to_diet(food, amount)
                    st.success(f"Added {amount}g of {desc}")
                    st.rerun()

    st.markdown("---")
    st.subheader("Your current diet list")
    if not st.session_state.diet_items:
        st.info("No foods added yet. Search above and add items with their approximate weight in grams.")
    else:
        for idx, item in enumerate(st.session_state.diet_items):
            c1, c2, c3 = st.columns([5, 2, 1])
            with c1:
                st.write(f"**{item['name']}**")
            with c2:
                st.write(f"{item['amount_g']} g")
            with c3:
                if st.button("🗑️", key=f"rm_{idx}"):
                    remove_food(idx)
                    st.rerun()
        st.button("Clear all", on_click=clear_diet)

# ===== TAB 2: Report =====
with tab2:
    if not st.session_state.diet_items:
        st.warning("Add some foods in the **Build Your Diet** tab first.")
    else:
        # Aggregate nutrients
        totals = {k: 0.0 for k in NUTRIENT_MAP.values()}
        for item in st.session_state.diet_items:
            for k, v in item["nutrients"].items():
                totals[k] = totals.get(k, 0) + v

        # Comparison table
        rows = []
        deficient = []
        for nutrient, rda_val in rda.items():
            intake = totals.get(nutrient, 0.0)
            pct = (intake / rda_val * 100) if rda_val > 0 else 0
            status = "✅ OK" if pct >= 80 else ("⚠️ Low" if pct >= 50 else "❌ Very Low")
            if pct < 80:
                deficient.append((nutrient, intake, rda_val, pct))
            rows.append({
                "Nutrient": nutrient,
                "Your Intake": round(intake, 1),
                "RDA Target": rda_val,
                "% of RDA": round(pct, 1),
                "Status": status,
            })

        df = pd.DataFrame(rows)

        st.subheader(f"Profile for {gender}, Age {age}")
        st.caption(f"Age group used for RDA: **{get_age_group(age)}** years")

        # Key metrics row
        m1, m2, m3, m4 = st.columns(4)
        cal = totals.get("Calories (kcal)", 0)
        pro = totals.get("Protein (g)", 0)
        m1.metric("Calories", f"{cal:.0f} kcal", f"{cal/rda['Calories (kcal)']*100:.0f}% of target")
        m2.metric("Protein", f"{pro:.1f} g", f"{pro/rda['Protein (g)']*100:.0f}% of RDA")
        m3.metric("Items logged", len(st.session_state.diet_items))
        m4.metric("Nutrients below 80%", len(deficient))

        st.markdown("### Detailed Comparison")
        st.dataframe(
            df.style.apply(
                lambda row: ["background-color: #FFCDD2" if row["% of RDA"] < 80 else "" for _ in row],
                axis=1,
            ),
            use_container_width=True,
            hide_index=True,
        )

        # Bar chart % of RDA
        st.markdown("### % of Recommended Intake")
        fig = px.bar(
            df,
            x="Nutrient",
            y="% of RDA",
            color="% of RDA",
            color_continuous_scale=["#E53935", "#FFB300", "#43A047"],
            range_color=[0, 150],
            text="% of RDA",
        )
        fig.add_hline(y=100, line_dash="dash", line_color="gray", annotation_text="100% RDA")
        fig.add_hline(y=80, line_dash="dot", line_color="orange", annotation_text="80% threshold")
        fig.update_layout(xaxis_tickangle=-35, height=450, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # Deficiencies & suggestions
        st.markdown("### Possible Nutrient Gaps & Food Ideas")
        if not deficient:
            st.success("Great job! Your logged diet meets or exceeds 80% of the RDA for all tracked nutrients.")
        else:
            st.write("Based on the foods you logged, you may be low on the following (educational estimate only):")
            for nutrient, intake, target, pct in deficient:
                suggestions = FOOD_SUGGESTIONS.get(nutrient, ["variety of whole foods"])
                st.markdown(
                    f"""
                    <div class="deficiency">
                        <strong>{nutrient}</strong>: {intake:.1f} / {target} ({pct:.0f}% of RDA)<br>
                        Try adding: {", ".join(suggestions[:5])}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.caption(
            "⚠️ This tool is for educational / school project purposes only. "
            "It is not medical advice. Consult a qualified nutritionist or doctor for personal recommendations."
        )

# ===== TAB 3: Info =====
with tab3:
    st.markdown("""
    ### How NutriCalcl works

    1. **Profile** – You enter age and gender. The app selects the matching age-group RDA values 
       from simplified NIH / National Academies Dietary Reference Intakes (DRI).
    2. **Food search** – Foods are looked up live via the free **USDA FoodData Central** API 
       (Foundation, SR Legacy and Survey datasets).
    3. **Amounts** – You specify how many grams of each food you ate. Nutrients are scaled 
       from the typical per-100 g values returned by the API.
    4. **Totals** – All logged items are summed for the key nutrients we track.
    5. **Comparison** – Intake is compared with RDA targets. Nutrients under **80%** of RDA 
       are flagged as possible gaps and common food sources are suggested.

    ### Nutrients tracked
    Calories, Protein, Carbohydrates, Total Fat, Fiber, Vitamin A, Vitamin C, Vitamin D, 
    Calcium, Iron, Magnesium, Potassium, Zinc.

    ### API note
    - Sign up for a free key: https://fdc.nal.usda.gov/api-key-signup.html  
    - On Streamlit Community Cloud go to **App settings → Secrets** and add:
      ```toml
      USDA_API_KEY = "your_key_here"
      ```
    - Without a personal key the shared `DEMO_KEY` is used (very limited rate – only for quick tests).

    ### Disclaimer
    Values are approximate and for learning purposes. Individual needs vary with activity level, 
    health status, pregnancy, etc. Always seek professional advice for dietary decisions.
    """)

# Footer
st.markdown("---")
st.caption("NutriCalcl • Capstone project • Built with Python + Streamlit • Data: USDA FoodData Central & NIH DRIs")
