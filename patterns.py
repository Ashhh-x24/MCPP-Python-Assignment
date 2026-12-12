"""Q2: Nested loops - multiplication tables from 1 to 10 as a neat grid."""

print("MULTIPLICATION TABLES (1 to 10)\n")

# Header row
print("    ", end="")
for col in range(1, 11):
    print(f"{col:4}", end="")
print()
print("    " + "-" * 40)

# Outer loop -> rows, inner loop -> columns
for row in range(1, 11):
    print(f"{row:2} |", end="")
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()  # move to next line after each row
