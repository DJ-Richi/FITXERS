# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Evitar que el programa es bloquegi si el fitxer està mal format: Suposa que tens un fitxer nombres.txt que hauria de contenir un nombre enter per línia. Fes un programaque llegeixi cada línia i la transformi en enter. Si alguna línia no és un enter vàlid, captura l’error i mostra un missatge, però continua amb la resta.
# Pista: int(...) pot generar ValueError.
# Especificacions: Programa que amb un fitxer que conte numeros enters trboar el error que hi ha.

# Obrim el fitxer en mode lectura
with open("nombres.txt", "r") as fitxer:
    # Llegim línia per línia
    for num_linia, linia in enumerate(fitxer, start=1):
        linia = linia.strip()  # eliminem espais i salts de línia
        try:
            valor = int(linia)  # intentem convertir a enter
            print(f"Línia {num_linia}: {valor}")
        except ValueError:
            print(f"Error a la línia {num_linia}: '{linia}' no és un nombre enter vàlid.")
