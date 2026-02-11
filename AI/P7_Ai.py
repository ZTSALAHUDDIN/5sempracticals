# Production System Example: Career Guidance
# Define rules as (conditions, conclusion)
rules = [
    (["likes_math", "likes_logic"], "Engineer"),
    (["likes_biology", "likes_helping"], "Doctor"),
    (["likes_creativity", "likes_drawing"], "Designer"),
    (["likes_writing", "likes_reading"], "Writer"),
    (["likes_public_speaking", "likes_leadership"], "Manager"),
    (["likes_coding", "likes_logic"], "Software Developer"),
    (["likes_business", "likes_networking"], "Entrepreneur"),
]

# Initial working memory (student's interests/skills)
working_memory = {
    "likes_math": True,
    "likes_logic": False,
    "likes_biology": False,
    "likes_helping": False,
    "likes_creativity": True,
    "likes_drawing": False,
    "likes_writing": False,
    "likes_reading": False,
    "likes_public_speaking": True,
    "likes_leadership": True,
    "likes_coding": False,
    "likes_business": True,
    "likes_networking": True
}

print("Initial Working Memory (Student Interests):")
print(working_memory)
print("\nApplying Production Rules...\n")

# Function to apply rules
def apply_rules(rules, wm):
    inferred = []
    for conditions, career in rules:
        if all(wm.get(cond, False) for cond in conditions):
            inferred.append(career)
    return inferred

# Apply rules to working memory
careers = apply_rules(rules, working_memory)

# Print results
if careers:
    print("Suggested Career Options:")
    for c in careers:
        print(" -", c)
else:
    print("No career suggestion matches the given interests.")
