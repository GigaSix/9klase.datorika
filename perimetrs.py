def calculate_perimeter(a, b):
return 2 * (a + b)

def main():
a = float(input("Ievadi malas a garumu: "))
b = float(input("Ievadi malas b garumu: "))

if a <= 0 or b <= 0:
print("Kļūda: malām jābūt lielākām par 0.")
return

perimeter = calculate_perimeter(a, b)
print(f"Perimetrs = {perimeter}")

if name == "main":
main()
