def taisnstura_perimetrs(a, b):
return 2 * (a + b)

def kvadrata_perimetrs(a):
return 4 * a

def trijstura_perimetrs(a, b, c):
return a + b + c

def main():
print("Izvēlies figūru:")
print("1 - Taisnstūris")
print("2 - Kvadrāts")
print("3 - Trijstūris")

izvele = input("Tava izvēle (1/2/3): ")

if izvele == "1":
a = float(input("Ievadi malas a garumu: "))
b = float(input("Ievadi malas b garumu: "))
if a > 0 and b > 0:
print(f"Taisnstūra perimetrs P = {taisnstura_perimetrs(a, b)}")
else:
print("Kļūda: malām jābūt lielākām par 0.")

elif izvele == "2":
a = float(input("Ievadi malas a garumu: "))
if a > 0:
print(f"Kvadrāta perimetrs P = {kvadrata_perimetrs(a)}")
else:
print("Kļūda: malai jābūt lielākai par 0.")

elif izvele == "3":
a = float(input("Ievadi malas a garumu: "))
b = float(input("Ievadi malas b garumu: "))
c = float(input("Ievadi malas c garumu: "))
if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
print(f"Trijstūra perimetrs P = {trijstura_perimetrs(a, b, c)}")
else:
print("Kļūda: šāds trijstūris neeksistē.")

else:
print("Kļūda: nepareiza izvēle.")

if name == "main":
main()
