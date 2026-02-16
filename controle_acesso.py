print("*** Controle de Acesso ao Escritorio ***")

acesso_escritorio = int(input("Digite a hora atual (formato 24 horas): "))

if 8 <= acesso_escritorio < 18:
    print("Acesso Permitido")  
else:
    print("Acesso Negado")   