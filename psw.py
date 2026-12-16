password = input ("ENTRE UR PASSWORD: ")
length = len(password)
    
print("length is:", length)
    
has_number = False
has_upper = False
    
for char in password:
    if char.isdigit():
      has_number = True
    if char.isupper():
      has_upper = True
    
if length >= 8 and has_number and has_upper:
     print("ur passw it is strong")
else:
     print("ur passw it is weak")

if length < 8:
     print("add more char")
if not has_number:
     print("add number")
if not has_upper:
     print("add upper")
            

    