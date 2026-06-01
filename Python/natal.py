angka1 = 1
string = ""

while angka1 <= 5: 
  angka2 = angka1
  
  while angka2 > 0:
    string = string + "*"
    angka2 = angka2 - 1
    
  string = string + "\n"
  angka1 = angka1 + 1 
  
print (string)