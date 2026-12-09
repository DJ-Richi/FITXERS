# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Crear el fitxer si no existeix: Intenta obrir un fitxer en mode lectura. Si no existeix, crea’l automàticament i escriu-hi una línia per defecte: "Fitxer creat automàticament".
# Pista: utilitza try-except amb open(...) en mode "r", i si falla, obre'l en mode "w".
# Especificacions: Programa que crei un fitxer si existeix no passa res en canvi si no existeix el crea i el llegeix automaticament.

try:
    # Intentem obrir el fitxer en mode lectura
    with open("dades.txt", "r") as fitxer:
        contingut = fitxer.read()
        print("Contingut del fitxer:")
        print(contingut)

except FileNotFoundError:
    # Si no existeix, el creem en mode escriptura
    with open("dades.txt", "w",) as fitxer:
        fitxer.write("Fitxer creat automaticament\n")
    print("El fitxer 'dades.txt' no existia. S'ha creat amb contingut per defecte.")
