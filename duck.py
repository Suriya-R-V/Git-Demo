a = int(input())
b = int(input())

print("Arithmetic Operations:")
print("Sum: ", a + b)
print("Difference: ", a - b)
print("Product: ",a * b)
print("Quotient: ", a // b)
print("Remainder:", a % b)
print("\n\nIncrement and Decrement Operations:")
a=a+1
print("Incremented first integer: ", a)
b=b-1
print("Decremented second integer: ", b)
print("\n\nCompound Assignment Operations: ")
a+=b
print("After += operation: ",a)
a-=b
print("After -= operation: ",a)
a*=b
print("After *= operation: ",a)
print("\n\nBitwise Shift Operations:")
print("First integer left shifted by 1:",a<<1)
print("Second integer right shifted by 1:",b>>1)
