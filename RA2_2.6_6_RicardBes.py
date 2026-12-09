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
    with open("resultats.txt", "w", encoding="utf-8") as fitxer:
        fitxer.write("Aquest és el contingut nou.\n")
    print("S'ha escrit correctament al fitxer resultats.txt.")
    # Pero si dona error.
except PermissionError:
    print("No es pot escriure al fitxer 'resultats.txt'. "
          "Comprova els permisos o si el fitxer és només de lectura.")
