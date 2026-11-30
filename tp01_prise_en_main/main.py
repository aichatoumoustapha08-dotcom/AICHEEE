module = "Programmation Python"
note_controle_continu = 14.5
note_projet = 16.0
note_examen = 11.0

moyenne = 0.2 * note_controle_continu + 0.2 * note_projet + 0.6 * note_examen

print(f"Module : {module}")
print(f"Moyenne pondérée : {moyenne:.2f}")

if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")
