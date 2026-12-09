# Exempel av att cast:a input

tal: int = int(input("Vilket tal ska vi dubbla? "))

print(tal * 2)
print(type(tal))
# type() är en så kallad Funktion och vi använder den här för att kontrollera
#   vad för "typ" det som vi har innanför parenteserna har.


print("---------")

tal2: str = input("Vilket tal ska vi dubbla? ")

print("Talet vi ska dubbla är: " + tal2 + " vilket blir:", int(tal2) * 2)
print(type(tal2))
