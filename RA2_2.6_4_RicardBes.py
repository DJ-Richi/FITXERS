# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 19/11/2024
# Versió: 1
#
# Descripció: Comptar línies: Llegeix un fitxer i mostra quantes línies té.
# Especificacions: Programa que obri un fixer i que llegeixi quantes linies hi ha.

# Obrim el fitxer en mode lectura.
with open("sortida.txt", "r") as fitxer:
    # Llegim totes les línies com una llista.
    linies = fitxer.readlines()

# Contem el nombre de línies.
nombre_de_linies = len(linies)

# Mostrem el resultat per pantalla.
print(f"El fitxer té {nombre_de_linies} línies.")
