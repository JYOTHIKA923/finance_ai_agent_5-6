import re

def extract_amount(text):
    text = text.replace(",", "")
    text_lower = text.lower()

    # ---------- 1. PRIORITY: TOTAL ----------
    total_match = re.search(r'total\s*[:\-]?\s*(\d+\.?\d*)', text_lower)
    if total_match:
        amount = float(total_match.group(1))
        if amount > 10:
            return amount

    # ---------- 2. UPI / SMS ----------
    upi_patterns = [
        r'rs\.?\s*(\d+\.?\d*)',
        r'inr\s*(\d+\.?\d*)',
        r'paid\s*(\d+\.?\d*)',
        r'debited\s*(\d+\.?\d*)',
        r'credited\s*(\d+\.?\d*)'
    ]

    for pattern in upi_patterns:
        match = re.search(pattern, text_lower)
        if match:
            amount = float(match.group(1))
            if amount > 10:
                return amount

    # ---------- 3. FALLBACK ----------
    numbers = re.findall(r'\d+\.?\d*', text)
    numbers = [float(n) for n in numbers if float(n) > 10]

    if numbers:
        numbers = sorted(numbers)

        for num in numbers:
            if 50 <= num <= 5000:
                return num

        return max(numbers)

    return 0.0