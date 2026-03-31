marks = []

for i in range(5):
    num = int(input("Enter marks: "))
    marks.append(num)

print("All marks:", marks)

for m in marks:
    if m >= 50:
        print(m, "→ Pass")
    else:
        print(m, "→ Fail")

        pass_count = 0
fail_count = 0

for m in marks:
    if m >= 50:
        print(m, "→ Pass")
        pass_count += 1
    else:
        print(m, "→ Fail")
        fail_count += 1

print("Total Pass:", pass_count)
print("Total Fail:", fail_count)