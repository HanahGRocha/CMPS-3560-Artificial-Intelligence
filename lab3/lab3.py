# Define knowledge base (KB) as a list of tuples where 
KB = [
    (["looks", "swims", "quacks"], "duck"),
    (["barks"], "dog"),
    (["hoots", "flies"], "owl")
]

# Goal to be inferred
q = "duck"

# Count of antecedents for each rule in KB
count = [3,1,2]

# List of inferred symbols
inferred = []

# Initial agenda (known facts)
agenda = ["barks", "hoots", "looks", "swims", "quacks"]

# Forward chaining loop
while agenda:
    p = agenda.pop(0)  # Get and remove first element from agenda
    
    # Check if goal is entailed
    if p == q:
        print("Goal is entailed!")
        break
    
    # If not already inferred, process the new fact
    if p not in inferred:
        inferred.append(p)
        
        for c in range(len(KB)):
            premise, consequent = KB[c]
            
            if p in premise:
                count[c] -= 1  # Decrement counter for the rules

            # If all antecedents are satisfied, add consequent to agenda
                if count[c] == 0:
                    agenda.append(consequent)

