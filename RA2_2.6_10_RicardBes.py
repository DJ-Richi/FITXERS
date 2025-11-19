# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 19/11/2024
# Versió: 1
#
# Descripció: Assegurar el tancament del fitxer (amb error): Simula una operació amb fitxers on pot haver-hi un error durant la lectura. Assegura’t que el fitxer es tanqui sempre, fins i tot si es produeix un error en llegir-lo.
# Pista: utilitza try-finally o millor encara: comprova què passa si no utilitzes with i ho fas tot manualment amb .open() i .close().
# Especificacions: Programa que instenti obrir un fitxer pero quant et dona error que salto el error en pantalla.

try:
    # Obrim el fitxer manualment
    fitxer = open("dades.txt", "r")

    # Simulem una lectura que pot fallar
    contingut = fitxer.read()
    print("Contingut del fitxer:")
    print(contingut)

    # Forcem un error per veure què passa
    raise ValueError("Error simulat durant la lectura")

except ValueError as e:
    print(f"S'ha produït un error: {e}")

finally:
    # Ens assegurem que el fitxer es tanqui sempre
    fitxer.close()
    print("El fitxer s'ha tancat correctament.")