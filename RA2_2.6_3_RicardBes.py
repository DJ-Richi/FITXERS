# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Afegir continguts: Afegeix una línia nova a un fitxer existent (sortida.txt) sense esborrar el que ja hi ha.
# Especificacions: Programa que crei un fixer de text amb contingut sese esborrar l'anterior text de l'anterior activitat.

# Obrim el fitxer en modo afegir ("a") que conserva el contingut anterior
with open("sortida.txt", "a",) as fitxer:
    fitxer.write("Quarta línia extra\n")

# Imprimim el resultat per pantalla.
print("S'ha afegit una nova línia al fitxer sortida.txt.")
