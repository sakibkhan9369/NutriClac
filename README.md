# 🥗 NutriCalcl

**Class 12 Capstone Project** – A Streamlit web application that calculates a user’s nutrition profile from the foods they log, compares it with Recommended Dietary Allowances (RDA) based on **age and gender**, and highlights nutrients that may be lacking along with food suggestions.

## Features

- User profile: age + gender → correct RDA targets (simplified NIH / DRI values)
- Live food search via **USDA FoodData Central API**
- Log multiple foods with weight in grams
- Automatic nutrient totals (calories, macros, key vitamins & minerals)
- Side-by-side comparison with RDA + % of target
- Interactive bar chart
- Deficiency flags (< 80 % of RDA) + practical food suggestions
- Clean, mobile-friendly Streamlit UI

## Tech Stack

- Python 3.9+
- Streamlit
- Requests (USDA API)
- Pandas + Plotly (tables & charts)

## Project Structure

```
NutriCalcl/
├── app.py                 # Main Streamlit application
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
└── data/
    ├── __init__.py
    └── rda_data.py        # RDA tables + nutrient mapping + food suggestions
```

## Local Run

```bash
# 1. Clone / download and enter folder
cd NutriCalcl

# 2. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
streamlit run app.py
```

Open the URL shown in the terminal (usually http://localhost:8501).

## USDA API Key (Recommended)

The app works with the shared `DEMO_KEY`, but rate limits are very low.

1. Get a **free** key: https://fdc.nal.usda.gov/api-key-signup.html  
2. Locally you can set an environment variable or just leave DEMO_KEY for testing.  
3. On **Streamlit Community Cloud**:
   - Go to your app → **Settings → Secrets**
   - Add:

   ```toml
   USDA_API_KEY = "your_key_here"
   ```

## Deploy on Streamlit Community Cloud

1. Push this folder to a **public GitHub repository** (name it `NutriCalcl` or similar).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **New app** → select the repository → set main file path to `app.py`.
4. (Optional but recommended) Add the `USDA_API_KEY` secret as shown above.
5. Deploy. Your live URL will look like `https://your-app-name.streamlit.app`.

## Disclaimer

This project is intended for **educational / school-capstone use only**.  
Nutrition values are approximate. Individual requirements vary. It is **not medical advice**. Consult a qualified healthcare professional for personal dietary guidance.

## Credits

- Food data: [USDA FoodData Central](https://fdc.nal.usda.gov/)
- RDA / DRI reference values adapted from NIH Office of Dietary Supplements & National Academies reports
- Built with [Streamlit](https://streamlit.io/)
