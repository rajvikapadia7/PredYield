# 🌾 PredYield — Crop Yield & Price Prediction for Indian Agriculture

> A machine learning web application that predicts **crop yield** and **market prices** for Indian farmers, built to address real agricultural challenges through data-driven insights.
>
> 📄 **Published:** SSRN Working Paper [3868700](https://ssrn.com/abstract=3868700) | Presented at **ICAST 2021**, University of Mumbai — Computer Engineering Department

---

## 📌 Overview

Indian agriculture is highly vulnerable to unpredictable weather, fluctuating market prices, and limited decision-support tools for farmers. **PredYield** tackles this by offering an interactive web interface where users can input farm-specific parameters and receive predictions for:

- **Crop Yield** — based on state, district, crop type, area, rainfall, temperature, fertilizer usage, soil type, and gross cropped area
- **Crop Market Price** — incorporating yield as an additional input to estimate expected market value

The app is designed to empower farmers and agri-stakeholders with actionable, data-driven forecasts.

---

## 🏆 Key Results

| Model | R² Score |
|---|---|
| **Decision Tree Regressor** | **0.96** ✅ Best |
| Gradient Boosting Regressor | 0.94 |
| Random Forest Regressor | 0.91 |
| Support Vector Machine (SVM) | 0.78 |

The Decision Tree Regressor was selected as the final model based on highest R² score across both yield and price prediction tasks. Predictions were validated by plotting actual vs. predicted values, confirming excellent model fit.

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| **Web Framework** | Flask (Python) |
| **ML Modeling** | scikit-learn (Decision Tree, Random Forest, Gradient Boosting, SVM) |
| **Data Processing** | pandas, NumPy |
| **Encoding** | OneHotEncoder (sklearn) |
| **Model Persistence** | joblib (.sav files) |
| **Visualization** | Static HTML charts |
| **Data Sources** | [FAO](https://www.fao.org/home/en/) · [World Bank](https://data.worldbank.org/) |

---

## 📁 Project Structure

```
PredYield/
│
├── app.py                  # Flask application — routes for yield & price models
├── requirements.txt        # Python dependencies
│
├── model/
│   ├── yield_model.py      # Yield prediction model training & logic
│   ├── price_model.py      # Price prediction model training & logic
│   ├── tempp.py            # Prediction helper functions (pred, pred2)
│   ├── Final.csv           # Merged dataset (FAO + World Bank)
│   └── *.sav               # Saved trained models & scalers
│
├── templates/              # HTML templates for Flask routes
│   ├── index.html          # Landing page
│   ├── ymodel.html         # Yield prediction form & results
│   ├── ymodel2.html        # Price prediction form & results
│   ├── data.html / data2.html
│   ├── general.html
│   ├── state1–20.html      # State-wise visualizations
│   ├── crop1–15.html       # Crop-wise visualizations
│   └── general1–8.html     # General agricultural charts
│
└── static/                 # Static assets (CSS, JS, chart images)
```

---

## 🌱 Crops Covered

Cassava · Maize · Plantains · Potatoes · Rice (paddy) · Sorghum · Soybeans · Sweet Potatoes · Wheat · Yams

---

## 🚀 How to Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/rajvikapadia7/PredYield.git
cd PredYield
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the Flask app**
```bash
python app.py
```

**4. Open in browser**
```
http://127.0.0.1:5000/
```

---

## 📊 Methodology

1. **Data Collection** — Sourced crop yield data from FAO and economic indicators from the World Bank
2. **Data Merging** — Integrated rainfall, temperature, and pesticide datasets into a unified dataframe
3. **Feature Engineering** — Applied One-Hot Encoding to categorical variables (state, district, crop, soil type); train/test split of 70:30
4. **Model Comparison** — Evaluated Decision Tree, Random Forest, Gradient Boosting, and SVM regressors using R² score
5. **Model Selection** — Decision Tree Regressor selected with R² = 0.96
6. **Deployment** — Served via Flask with an interactive multi-page UI including state-wise and crop-wise visualizations

---

## 👩‍💻 My Role

- Designed and executed the **end-to-end data pipeline** (collection → merging → cleaning → encoding)
- Built and evaluated all **ML models**, selecting the best performer
- Created **data visualizations** for state-wise and crop-wise analysis
- Conducted **model analysis** and interpreted results for the research paper

---

## 📄 Publication

> **PredYield: Crop Yield and Price Prediction for Indian Agriculture**
> Presented at ICAST 2021 — International Conference on Advances in Science & Technology
> University of Mumbai, Computer Engineering Department
> 📎 [SSRN Abstract 3868700](https://ssrn.com/abstract=3868700)

---

## 📬 Contact

**Rajvi Kapadia**
[LinkedIn](https://www.linkedin.com/in/rajvi-k) · [GitHub](https://github.com/rajvikapadia7)
