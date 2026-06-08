import tkinter as tk
from collections import Counter
import re

def analyser_texte():
    # 1. Récupérer le texte de la zone Text()
    contenu = zone_saisie.get("1.0", "end-1c").strip()
    
    if not contenu:
        label_resultat.config(text="Veuillez entrer du texte !")
        return
    
    mots = re.findall(r'\w+', contenu.lower())
    
    # 2. Calculs avec les SETS
    mots_uniques = set(mots)
    lettres_utilisees = set(contenu.lower().replace(" ", "")) # On ignore les espaces
    
    frequence = Counter(mots).most_common(3)
    top_mots = ", ".join([f"{m} ({c})" for m, c in frequence])

    # 3. Affichage des résultats
    resultat_formate = (
        f"--- Résultats ---\n"
        f"Nombre de mots uniques : {len(mots_uniques)}\n"
        f"Lettres distinctes utilisées : {len(lettres_utilisees)}\n"
        f"Top 3 mots : {top_mots}"
    )
    label_resultat.config(text=resultat_formate)

fenetre = tk.Tk()
fenetre.title("Analyseur de Texte Intelligent")
fenetre.geometry("500x550")
fenetre.config(padx=20, pady=20)

tk.Label(fenetre, text="Entrez votre texte source :", font=("Arial", 10, "bold")).pack()

zone_saisie = tk.Text(fenetre, height=10, font=("Courier", 10))
zone_saisie.pack(fill="x", pady=10)

btn_analyser = tk.Button(
    fenetre, 
    text="Lancer l'Analyse", 
    command=analyser_texte,
    bg="#4CAF50", 
    fg="white",
    font=("Arial", 10, "bold")
)
btn_analyser.pack(pady=10)

label_resultat = tk.Label(
    fenetre, 
    text="Les résultats apparaîtront ici...", 
    justify="left", 
    font=("Arial", 11),
    relief="sunken",
    padx=10,
    pady=10,
    width=50,
    height=8
)
label_resultat.pack(pady=10)

fenetre.mainloop()