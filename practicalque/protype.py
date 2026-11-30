def product_type(price):
    if price > 500:
        return "premium"
    if price < 500:
        return "discounted"
    
