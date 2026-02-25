# Programa que analisa um nome completo.
# Mostra o nome em maiúsculo, minúsculo,
# quantidade total de letras (sem espaços),
# tamanho do primeiro, segundo e último nome.

nome = input("Digite aqui o seu nome completo: ").strip()
n = nome.split()

print(f"\nAqui está o seu nome completo todo maiúsculo! {nome.upper()}\n")
print(f"E esse é o seu nome completo todo minúsculo! {nome.lower()}\n")
print(f"O seu nome tem {len(nome.replace(' ',''))} letras!\n")

print(f"Seu primeiro nome tem {len(n[0])} letras!\n") 

if len(n) > 1:
    print(f"E seu segundo nome tem {len(n[1])} letras!\n")
    print(f"Seu último nome tem {len(n[-1])} letras!\n")
else:
    print("Você digitou apenas um nome.\n")