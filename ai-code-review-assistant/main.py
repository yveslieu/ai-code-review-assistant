from reviewer import CodeReviewer

sample_code = """
for i in range(5):
    print(i)
"""

reviewer = CodeReviewer()

feedback = reviewer.review(sample_code)

print("\nAI Code Review Results")
print("-" * 30)

for item in feedback:
    print(f"- {item}")
