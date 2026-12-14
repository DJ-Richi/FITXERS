# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Comprovar si el fitxer existeix abans de llegir-lo: Fes un programa que intenti llegir un fitxer anomenat dades.txt, però abans comprovi si existeix. Si no existeix, mostra un missatge d’error amigable.
# Pista: utilitza os.path.exists() o captura l’error FileNotFoundError.
# Especificacions: Programa que et digui si existeix un fitxer o no.

try:
    # Intentem obrir el fitxer en mode escriptura
   with open("dades.txt", "r") as fitxer:
        contingut = fitxer.read()
        print(contingut)
    # Pero si dona error.
except FileNotFoundError:
    print("Error: el fitxer 'dades.txt' no existeix.")
