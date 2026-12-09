# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Llegir i escriure: Obre un fitxer en mode lectura i escriptura (r+). Mostra el contingut per pantalla i afegeix una línia al final sense esborrar el contingut anterior.
# Especificacions: Programa que obri un fixer en mode lectura i escriptura i que mosti el contingut per pantalla.

# Obrim el fitxer en mode lectura i escriptura
with open("sortida.txt", "r+",) as fitxer:
    # Llegim i mostrem el contingut actual
    contingut = fitxer.read()
    print("Contingut actual del fitxer:")
    print(contingut)

    # Afegim una línia nova al final
    fitxer.write("Línia afegida amb r+\n")

print("S'ha afegit una nova línia al final del fitxer.")
