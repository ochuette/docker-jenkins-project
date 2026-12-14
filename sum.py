
import sys

# Check if two arguments are provided
if len(sys.argv) != 3:
    print("Error: Two arguments are required.")
    sys.exit(1)

# Convert arguments to numbers
try:
    arg1 = float(sys.argv[1])
    arg2 = float(sys.argv[2])
except ValueError:
    print("Error: Arguments must be numbers.")
    sys.exit(1)

# Calculate the sum
result = arg1 + arg2

# Display the result
print(result)
