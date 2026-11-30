def consultation(age,fee):
    if age >= 60:
        return fee - (fee * 0.20)
    elif age > 1 and age <= 59:
        return fee

