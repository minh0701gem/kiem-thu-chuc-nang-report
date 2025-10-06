from datetime import datetime

# NODE 1 (Entry)
def get_aespa_discount(age: int, time_str: str) -> str:
    try:
        # NODE 2 (Decision: age valid?)
        if not isinstance(age, int) or not (0 <= age <= 130):
            # NODE 3
            return "Invalid Input"
        
        # NODE 4 (Decision: time valid?) - Implicit in try/except
        purchase_time = datetime.strptime(time_str, "%H:%M").time()
    except (ValueError, TypeError):
        # NODE 5
        return "Invalid Input"

    # NODE 6
    lunch_start = datetime.strptime("11:00", "%H:%M").time()
    lunch_end = datetime.strptime("13:00", "%H:%M").time()

    # NODE 7 (Decision: is lunchtime?)
    if lunch_start <= purchase_time <= lunch_end:
        # NODE 8
        return "10% Discount"
    
    # NODE 9 (Decision: is child?)
    if 0 <= age <= 9:
        # NODE 10
        return "5% Discount"
    
    # NODE 11
    return "No Discount"
# NODE 12 (Exit)