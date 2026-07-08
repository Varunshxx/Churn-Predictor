# 📉 Customer Churn Predictor

A machine-learning–powered Streamlit dashboard that predicts the probability a telecom customer will churn, based on their account and service details.

## ✨ Features

- **Interactive UI** — sliders and dropdowns to enter customer attributes in real time.
- **Churn probability score** — displays the model's predicted churn likelihood as a percentage.
- **Risk classification** — colour-coded alerts:
  - 🔴 **High risk** (> 60 %) — proactive retention outreach recommended.
  - 🟡 **Medium risk** (30 – 60 %) — monitor / consider a check-in.
  - 🟢 **Low risk** (≤ 30 %) — customer appears stable.
- **Pre-trained XGBoost model** — no training step required; model is loaded from `churn_model.joblib`.

---

## 🗂 Project Structure

```
churn_predictor/
├── app.py                  # Streamlit dashboard (entry point)
├── churn_model.joblib      # Serialised, pre-trained XGBoost model
├── churn_analysis.ipynb    # EDA & model-training notebook
├── requirements.txt        # Python dependencies
└── README.md
```

---

## 🧠 Model

The model was trained on the **IBM Telco Customer Churn** dataset. Key engineered features include:

| Feature | Description |
|---|---|
| `tenure` | Months the customer has been with the company |
| `MonthlyCharges` | Current monthly bill |
| `TotalCharges` | `monthly_charges × tenure` |
| `num_services` | Count of add-on services subscribed |
| `avg_monthly_spend` | Average spend per month over the customer's lifetime |
| `tenure_bucket` | Categorical tenure band (0-6 mo, 6-12 mo, 1-2 yr, …) |

Full EDA, feature engineering, and training steps are documented in [`churn_analysis.ipynb`](churn_analysis.ipynb).

---

## ⚙️ Local Setup

### Prerequisites

- **Python 3.11** (recommended; required for compatible dependency versions)
- `pip`

### Install & Run

```bash
# 1. Clone the repository
git clone https://github.com/Varunshxx/Churn-Predictor.git
cd churn_predictor

# 2. Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

Open the URL printed in the terminal (default: **http://localhost:8501**).

---

## 🖥 Usage

1. Adjust the **sliders** and **dropdowns** on the left and right panels to match the customer's profile.
2. Click **"Predict churn risk"**.
3. The predicted churn probability and a risk-level alert will appear below the button.

**Input fields:**

| Field | Type | Range / Options |
|---|---|---|
| Tenure | Slider | 0 – 72 months |
| Monthly Charges | Slider | $18 – $120 |
| Contract | Dropdown | Month-to-month · One year · Two year |
| Internet Service | Dropdown | DSL · Fiber optic · No |
| Payment Method | Dropdown | Electronic check · Mailed check · Bank transfer · Credit card |
| Tech Support | Dropdown | Yes · No |
| Online Security | Dropdown | Yes · No |
| Paperless Billing | Dropdown | Yes · No |
| Has Partner | Dropdown | Yes · No |
| Senior Citizen | Dropdown | 0 · 1 |

---

## 🚀 Deployment

### Streamlit Community Cloud

1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your repository, set the branch to `main`, and set the **Main file path** to `app.py`.
4. Click **Deploy**.

> **Python version**: Streamlit Cloud defaults to the latest Python release. To pin Python 3.11 (required for `scikit-learn==1.6.1` and `xgboost==2.1.4`), add a `.python-version` file at the repository root:
>
> ```
> 3.11
> ```

---

## 📦 Dependencies

```
streamlit>=1.20
pandas>=1.5
numpy>=1.24
scikit-learn==1.6.1
joblib>=1.2
xgboost==2.1.4
```

Install all at once:

```bash
pip install -r requirements.txt
```

---

## 📄 License

This project is provided as-is for educational and demonstration purposes. Feel free to fork and adapt it. For questions or improvements, open an issue or contact the maintainer.
