# Real Estate ROI Calculator

This project is a **Streamlit web app** that helps estimate the return on investment (ROI) for a rental property.  
It allows you to plug in basic deal numbers (purchase price, down payment, rent, expenses, etc.) and see metrics like **cash flow** and **cash-on-cash return**.

---

##  What it Does

The app typically lets you:

- Enter **purchase price**, **down payment**, **loan terms**
- Enter **monthly rent** and **monthly operating expenses** (taxes, insurance, utilities, maintenance, etc.)
- Estimate:
  - Monthly and annual **cash flow**
  - **Cash-on-cash return (%)**
  - Basic ROI-style metrics to compare deals

The core logic is implemented in `app.py`.

---

##  Project Structure

```text
real_estate_roi/
├── app.py           # main Streamlit app
├── styles/          # optional styles / CSS / assets
├── README.md
├── requirements.txt
└── .gitignore