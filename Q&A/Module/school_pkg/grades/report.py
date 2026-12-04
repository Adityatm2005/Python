def letter_grade(pct):
    result = ""
    if pct >= 90:
        result = 'A'
    elif pct >= 80:
        result = 'B'
    elif pct >= 70:
        result = 'C'
    elif pct >= 60:
        result = 'D'
    else:
        result = 'F'
    return result