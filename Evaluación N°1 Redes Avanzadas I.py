vlan = int(input("Ingrese el número de VLAN para verificar su rango: "))

if vlan >= 1 and vlan <= 1005:
    print("La VLAN " + str(vlan) + " corresponde al rango normal.")
elif vlan >= 1006 and vlan <= 4094:
    print("La VLAN " + str(vlan) + " corresponde al rango extendido.")
else:
    print("El número de VLAN " + str(vlan) + " no es válido o está fuera de rango.")