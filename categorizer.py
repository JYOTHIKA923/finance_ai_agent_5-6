def categorize_expense(text):
    text = text.lower()

    if any(x in text for x in ["uber", "ola", "bus", "rapido"]):
        return "Transport"

    elif any(x in text for x in ["restaurant", "food", "zomato", "swiggy"]):
        return "Food"

    elif any(x in text for x in ["movie", "netflix", "amazon prime", "hotstar"]):
        return "Entertainment"

    elif any(x in text for x in ["amazon", "flipkart", "myntra"]):
        return "Shopping"

    elif any(x in text for x in ["upi", "gpay", "phonepe", "paytm"]):
        return "Others"

    else:
        return "Others"