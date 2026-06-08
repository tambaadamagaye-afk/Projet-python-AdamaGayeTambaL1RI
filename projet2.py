import tkinter as tk

def changer_couleur(rgb):
    hex_color = "#%02x%02x%02x" % rgb
    

    fenetre.config(bg=hex_color)
    
    label_hex.config(text=f"Code Hex : {hex_color.upper()}", bg=hex_color)

# 1. Création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Générateur de Palettes")
fenetre.geometry("400x300")

# 2. Liste de tuples RGB 
couleurs = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 165, 0)]

label_hex = tk.Label(fenetre, text="Sélectionnez une couleur", font=("Arial", 14, "bold"))
label_hex.pack(pady=20)

# 3. Création dynamique des boutons
for coul in couleurs:
    btn_color = "#%02x%02x%02x" % coul
    
    btn = tk.Button(
        fenetre, 
        text=f"Couleur RGB {coul}", 
        command=lambda c=coul: changer_couleur(c),
        bg=btn_color,
        fg="white" if sum(coul) < 300 else "black" # Lisibilité du texte
    )
    btn.pack(fill='x', padx=50, pady=5)

fenetre.mainloop()