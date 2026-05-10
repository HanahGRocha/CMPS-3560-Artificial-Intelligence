# Membership Function

def membership(value, fuzzy_set):
    for i in range(len(fuzzy_set) - 1):
        (y1, x1) = fuzzy_set[i]
        (y2, x2) = fuzzy_set[i+1]
        if x1 <= value <= x2:
            return y1 + (y2 - y1) * ((value - x1) / (x2 - x1))
    return 0.0

# Fuzzy Sets
#Given sets in lab instruction
#none = ((1.0,0), (0.75,0.1), (0.50,0.2), (0.25,0.3), (0.0,0.4))
#bottle = ((0.0,0.2), (0.5,0.5), (1.0,1.0), (0.5,1.5), (0.0,2.0))
#alot = ((0.0,1.0), (0.25,1.25), (0.5,1.5), (0.75,1.75), (1.0,2.0))

#Bottle
#From lab6.py
none = ((1.0,0), (0.75,0.1), (0.50,0.2), (0.25,0.3), (0.0,0.4))
bottle = ((0.0,0.2), (0.5,0.5), (1.0,1.0), (0.5,1.5), (0.0,2.0))
alot = ((0.0,1.0), (0.25,1.25), (0.5,1.5), (0.75,1.75), (1.0,2.0))

#Given sets in lab instruction
#moderate = ((1.0,48), (0.66,52), (0.33,68), (0.0,72), (0.33,78), (0.66,84), (1.0,92))
#hot = ((0.0,72), (0.3,78), (0.6,84), (0.9,92), (1.0,104))

#Temperature
#From lab6.py
moderate = ((1.0,32), (0.75,50), (0.5,70), (0.25,90), (0.0,120))
hot = ((0.0,50), (0.25,70), (0.5,90), (0.75,100), (1.0,120))

#Given sets in lab instruction
#short = ((1.0,0.1), (0.66,0.5), (0.33,1.0), (0.0,5.0), (0.0,10.0), (0.0,50.0))
#medium = ((0.0,0.1), (0.33,0.5), (1.0,1.0), (0.66,5.0), (0.33,10.0), (0.0,20.0))
#long = ((0.0,1.0), (0.33,5.0), (0.66,10.0), (1.0,20.0), (1.0,50.0))

#Distance
#From lab6.py
short = ((1.0,0.25), (0.75,0.5), (0.5,1.0), (0.25,1.5), (0.0,2.0))
medium = ((0.0,0.25), (0.5,1.0), (1.0,2.5), (0.5,5.0), (0.0,10.0))
long = ((0.0,1.0), (0.25,5.0), (0.5,10.0), (0.75,15.0), (1.0,20.0))


# Mamdani Inference Implementation
def mamdani_inference(L, T):
    # Evaluate rule antecedents
    rule1ant = membership(L, short)
    rule2ant = min(membership(L, medium), membership(T, moderate))
    rule3ant = max(membership(L, long), membership(T, hot))

    # Apply center of gravity equation
    numerator = 0.0
    denominator = 0.0

    for x in range(0, 21):  # 0 to 2L
        x_val = x / 10.0
        u_x = max(
            rule1ant * membership(x_val, none),
            rule2ant * membership(x_val, bottle),
            rule3ant * membership(x_val, alot)
        )
        numerator += u_x * x_val
        denominator += u_x

    recommendation = numerator / denominator if denominator != 0 else 0.0
    return recommendation

# Example Test
print("Example Test Case:")
L = 7.0  # Distance in miles
print("L = 7.0")
T = 85.0  # Temperature in Fahrenheit
print("T = 85.0")
recommendation = mamdani_inference(L, T)
print("mamdani_inference(L, T)")
print(f"Recommended water amount: {recommendation:.2f} L")

#Example Test Case
T = 30  # Extremely cold temperature
L = 0.25  # Short distance

rule1ant = membership(L, short)  # 1.0 for short
rule2ant = min(membership(T, moderate), membership(L, medium))  # Cold and Short
rule3ant = max(membership(T, hot), membership(L, long))  # Cold, Short

# Center of gravity calculation (Mamdani Inference)
numerator = 0
denominator = 0
for x in range(0, 21):  # Considering water from 0 to 2L in steps of 0.1L
    x = x * 0.1  # scaling from 0 to 2L
    u_x = rule1ant * membership(x, none) + rule2ant * membership(x, bottle) + rule3ant * membership(x, alot)
    numerator += u_x * x
    denominator += u_x

Recommendation = numerator / denominator
print("Example Test Case:")
print("L = 30")
print("T = 0.25")
print("mamdani_inference(L, T)")
print(f"Recommended water amount: {Recommendation:.2f} L")
