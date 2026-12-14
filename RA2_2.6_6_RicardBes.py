# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Gestionar errors d'escriptura: Escriu un programa que intenti escriure en un fitxer anomenat resultats.txt, però gestiona l'error que es pot produir si el fitxer és només de lectura o si el sistema impedeix escriure-hi (permisos denegats).
# Pista: captura PermissionError.
# Especificacions: Programa que et digui si existeix un fitxer o no.

try:
    # Intentem obrir el fitxer en mode escriptura
   with open("dades.txt", "r") as fitxer:
        contingut = fitxer.read()
        print(contingut)
    # Pero si dona error.
except FileNotFoundError:
    print("Error: el fitxer 'dades.txt' no existeix.")
