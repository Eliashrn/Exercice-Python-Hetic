from outils import convertir_note, mention, moyenne

notes_brutes = ["12,5", "15", "abc", "9", "18,25"]

notes_converties = [convertir_note(note) for note in notes_brutes]
notes_valides = [note for note in notes_converties if note is not None]

moyenne_generale = moyenne(notes_valides)

print(f"Notes ignorées : {len(notes_brutes) - len(notes_valides)}")
print(f"Moyenne : {moyenne_generale:.2f}")
print(f"Mention : {mention(moyenne_generale)}")
