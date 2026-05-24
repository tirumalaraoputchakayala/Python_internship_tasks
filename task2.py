print("===== STUDENT RESULT ANALYSIS SYSTEM =====")

# Student details
name = input("Enter student name: ")
marks = int(input("Enter student marks: "))

# Comparison Operators
print("\n--- RESULT ANALYSIS ---")


# Final Result
print("\n--- FINAL RESULT ---")

if marks >= 90:
    print(name, "got Grade A+")
elif marks >= 75:
    print(name, "got Grade A")
elif marks >= 60:
    print(name, "got Grade B")
elif marks >= 35:
    print(name, "got Grade C")
else:
    print(name, "Failed")

