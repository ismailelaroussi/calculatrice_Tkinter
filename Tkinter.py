import tkinter as tk


def ajouter(val):
    ecran.insert(tk.END, val)

def calculer():
    try:
        resultat = eval(ecran.get())
        ecran.delete(0, tk.END)
        ecran.insert(0, resultat)
    except:
        ecran.delete(0, tk.END)
        ecran.insert(0, "Erreur")

def effacer():
    ecran.delete(0, tk.END)


fenetre = tk.Tk()
fenetre.title("Calculatrice")
fenetre.geometry("340x450")
fenetre.config(bg="#2C3E50")   # Fond bleu foncé

# ---------------- Écran ----------------

ecran = tk.Entry(
    fenetre,
    font=("Arial", 22),
    justify="right",
    bg="white",
    fg="black",
    bd=5
)
ecran.pack(fill="x", padx=10, pady=10)

# ---------------- Cadre des boutons ----------------

frame = tk.Frame(fenetre, bg="#2C3E50")
frame.pack()

boutons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

ligne = 0
colonne = 0

for b in boutons:

    if b == "=":
        couleur = "#27AE60"      # Vert
        commande = calculer

    elif b in ["+", "-", "*", "/"]:
        couleur = "#E67E22"      # Orange
        commande = lambda x=b: ajouter(x)

    else:
        couleur = "#3498DB"      # Bleu
        commande = lambda x=b: ajouter(x)

    tk.Button(
        frame,
        text=b,
        width=5,
        height=2,
        font=("Arial", 18, "bold"),
        bg=couleur,
        fg="white",
        activebackground="#1ABC9C",
        command=commande
    ).grid(row=ligne, column=colonne, padx=5, pady=5)

    colonne += 1
    if colonne == 4:
        colonne = 0
        ligne += 1


tk.Button(
    fenetre,
    text="C",
    font=("Arial", 18, "bold"),
    bg="#E74C3C",     # Rouge
    fg="white",
    command=effacer
).pack(fill="x", padx=10, pady=10)

fenetre.mainloop()