def membership(inputValue, fuzzySet):
    closest_value = None
    min_distance = float('inf')

    for p in fuzzySet:
        fuzzyValue, crisp = p
        if crisp == inputValue:
            return fuzzyValue
        distance = abs(crisp - inputValue)
        if distance < min_distance:
            min_distance = distance
            closest_value = fuzzyValue

    return closest_value

def inverseMembership(fuzzyValue, fuzzySet):
    closest_value = None
    min_distance = float('inf')

    for p in fuzzySet:
        membershipValue, crisp = p
        distance = abs(membershipValue - fuzzyValue)
        if distance < min_distance:
            min_distance = distance
            closest_value = crisp

    return closest_value

# Define fuzzy sets

#Water Sets
none = ((1.0, 0), (0.75, 0.1), (0.5, 0.2), (0.25, 0.3), (0.0, 0.4))
bottle = ((0.0, 0.2), (0.5, 0.5), (1.0, 1.0), (0.5, 1.5), (0.0, 2.0))
alot = ((0.0, 1.0), (0.25, 1.25), (0.5, 1.5), (0.75, 1.75), (1.0, 2.0))

#Distance Sets
short = ((1.0, 0.25), (0.75, 0.5), (0.5, 1.0), (0.25, 1.5), (0.0, 2.0))
medium = ((0.0, 0.25), (0.5, 1.0), (1.0, 2.5), (0.5, 5.0), (0.0, 10.0))
long = ((0.0, 1.0), (0.25, 5.0), (0.5, 10.0), (0.75, 15.0), (1.0, 20.0))

#Temperature Sets
moderate = ((1.0, 32), (0.75, 50), (0.5, 70), (0.25, 90), (0.0, 120))
hot = ((0.0, 50), (0.25, 70), (0.5, 90), (0.75, 100), (1.0, 120))

# Test cases for membership function
print("Testing membership function")
print(membership(2.0, bottle))  # Expected: 0.0
print(membership(1.3, bottle))  # Should approximate 0.5
print(membership(-3, bottle))  # Should approximate 0.0
print(membership(1.0, bottle))  # Should approximate 1.0
print(membership(0.3, bottle))  # Should approximate 0.0
print(membership(0.712321345, bottle))  # Should approximate 0.5
print(membership(10000, bottle))  # Should approximate 0.0


print("Testing inverseMembership function")
print(inverseMembership(0.0, bottle))  # Expected: 0.2
print(inverseMembership(0.2, bottle))  # Expected: 0.2
print(inverseMembership(0.5, bottle))  # Expected: 0.5
print(inverseMembership(0.8, bottle))  # Expected: 1.0
print(inverseMembership(1.0, bottle))  # Expected: 1.0

# Monotonic Inference Test
print("Testing Monotonic Inference")
km = 3
temp = 80
fuzzyDistance = membership(km, long)
fuzzyTemp = membership(temp, hot)
premiseFuzzy = max(fuzzyDistance, fuzzyTemp)
crispOutput = inverseMembership(premiseFuzzy, alot)
print(f"The user walked {km}km and it is {temp}F. Fuzzy system recommends {crispOutput}L of water.")

