# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 09/12/2026
# Versió: 1
#
# Descripció: Escriure en un fitxer: Crea un programa que escrigui les següents 3 línies en un fitxer nou anomenat sortida.txt. El contingut anterior (si n'hi ha) ha de desaparèixer.
# Especificacions: Programa que crei un fixer de text amb primera, segona i tercera linia.

# Obrim el fitxer en modo escriptura ("w") que borra el contingut anterior
with open("sortida.txt", "w",) as fitxer:
    fitxer.write("Primera línia\n") # les "\n" serveixen per parrafar el text i que no estigui en una sola linia.
    fitxer.write("Segona línia\n")
    fitxer.write("Tercera línia\n")

# Imprimim el resultat per pantalla.
print("Les línies s'han escrit al fitxer sortida.txt.")
