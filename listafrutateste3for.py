lista_frutas = []
limite_max = 10

print("-" * 40)
print(f"Digite até {limite_max} de frutas. Digite STOP para terminar antes.")
print("-" * 40)

for i in range(limite_max):
    frutas_choice = input(f"Adicione frutas a sua lista! {i + 1}/{limite_max}: ").strip()
    if frutas_choice.lower() == "stop":
        print("Você pediu para parar. Lista encerrada.")
        break
    elif not frutas_choice:
        print("Campo em branco. Tente novamente.")
        continue
    elif frutas_choice in lista_frutas:
        print(f"'{frutas_choice}' já está na lista. Tente outra.")
        continue
    else:
        lista_frutas.append(frutas_choice)

print("-" * 40)
print("Frutas disponíveis na lista: ", lista_frutas)
print("-" * 40)





