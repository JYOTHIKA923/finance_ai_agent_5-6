# finance_ai_agent_5-6
Automated Expense Manager using OCR to extract amounts from receipts/UPI screenshots, categorize expenses, visualize spending, and generate AI-based financial advice

#  Automated Expense Manager (Week 5–6)

##  Project Overview

This project is part of **Domain Specialization (Week 5–6)**, where I built an **Automated Expense Manager** that extracts financial data from payment screenshots and provides smart insights.

The system uses **OCR (Optical Character Recognition)** to read text from images, intelligently detects the **total amount**, categorizes expenses, and generates **AI-based financial advice**.

---

##  Key Features

###  1. OCR-Based Expense Extraction

* Upload payment screenshots (UPI / receipts)
* Extract text using Tesseract OCR
* Image preprocessing using OpenCV for better accuracy

###  2. Smart Amount Detection

* Detects total amount using keyword-based logic
* Handles:

  * Receipts (Total / Grand Total)
  * UPI transactions (Paid / Debited)
* Filters incorrect values using intelligent rules

###  3. Automatic Categorization

* Classifies expenses into:

  * Food 
  * Transport 
  * Shopping 
  * Entertainment 
  * Others

###  4. Expense Tracking & Reports

* Stores data in CSV
* Displays:

  * All expenses
  * Top expenses
  * Category-wise spending

###  5. Visual Analytics

* Bar chart for category spending
* Pie chart for distribution
* Line chart for expense trend

###  6. AI Financial Advisor

* Uses LLM (LLaMA3 via Ollama)
* Generates:

  * Spending analysis
  * Category insights
  * Practical saving tips

###  7. Expense Prediction

* Predicts next month's spending based on past data

###  8. Savings Goal Tracker

* Set savings goals
* Track remaining amount

###  9. Export Feature

* Download expense report as CSV

---

##  Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **OCR:** Tesseract OCR
* **Image Processing:** OpenCV
* **Data Handling:** Pandas
* **Visualization:** Matplotlib
* **AI Model:** LLaMA3 (via Ollama)

---

##  Project Structure

```
├── app.py              # Main Streamlit app
├── ocr.py              # OCR + image preprocessing
├── utils.py            # Amount extraction logic
├── categorizer.py      # Expense categorization
├── storage.py          # Save/load CSV data
├── advisor.py          # AI financial advice
├── predictor.py        # Expense prediction
├── goals.py            # Savings goal logic
├── expenses.csv        # Stored expense data
├── requirements.txt    # Dependencies
└── README.md           # Project documentation
```

---

## How to Run

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd <repo-folder>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

Download and install from:
https://github.com/tesseract-ocr/tesseract

Update path in `ocr.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
```

### 4. Run Application

```bash
streamlit run app.py
```

---

##  Debug Features

* Displays extracted OCR text
* Shows all detected numbers
* Helps identify incorrect extraction cases

---

##  Improvements Implemented (Week 5–6)

*  Enhanced OCR accuracy using OpenCV preprocessing
*  Improved amount extraction logic (keyword + fallback)
*  Added UPI & invoice detection
*  Smart filtering of incorrect values
*  Added expense prediction feature
*  Integrated AI-based financial advice
*  Added savings goal tracking

---

##  Learning Outcomes

* Applied OCR in real-world financial use case
* Built intelligent data extraction logic
* Integrated AI model for personalized advice
* Developed full-stack data-driven application

---

##  Future Enhancements

*  Highlight detected amount on image
*  Integrate with UPI apps for real-time tracking
*  Store data in cloud database
*  Advanced ML-based expense prediction
*  Improve OCR accuracy using deep learning

---

##  Author

**Trisha Gowda**

---

##  Conclusion

This project demonstrates how AI + OCR can automate personal finance tracking and provide meaningful financial insights, making expense management smarter and more efficient.
