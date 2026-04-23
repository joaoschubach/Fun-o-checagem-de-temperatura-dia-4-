temperaturas = []
for i in range(5):
    temp = int(input(f"Digite a temperatura do compressor {i+1} em °C: "))
    temperaturas.append(temp)


def verificar_alarmes(temperatura):
    if temperatura == "sair":
        return
    if temperatura<70:
        print("Operação normal")
    elif temperatura >= 70 and temperatura < 90:
        print("ATENÇÃO - temperatura elevada")
    elif temperatura >= 90 :
        print("ALARME - temperatura crítica")
    
for i in range(5):
    verificar_alarmes(temperaturas[i])
    
