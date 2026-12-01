nome = "GaBrieL"

print(nome.lower())  # gabriel
print(nome.upper())  # GABRIEL
print(nome.title())  # Gabriel

texto = "   Python é uma linguagem de programação!   "
print(texto + ".")  #    Python é uma linguagem de programação!   
print(texto.strip() + ".")  # Python é uma linguagem de programação!
print(texto.rstrip() + ".")  # Python é uma linguagem de programação!
print(texto.lstrip() + ".")  #    Python é uma linguagem de programação!

menu = "Python"

print("####" + menu + "####") # ####Python####
print(menu.center(14))#      Python     
print(menu.center(14, "#")) # ####      Python      ####