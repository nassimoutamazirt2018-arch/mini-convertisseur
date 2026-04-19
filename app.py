import tkinter as tk
from tkinter import ttk
import utils

# -----------------------------
#   FENÊTRE PRINCIPALE
# -----------------------------
root = tk.Tk()
root.title("Mini Convertisseur")
root.geometry("400x350")
root.resizable(False, False)

# -----------------------------
#   ZONE DYNAMIQUE
# -----------------------------
zone = tk.Frame(root)
zone.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
result_label.pack(pady=10)

# -----------------------------
#   FONCTION POUR AFFICHER LES CHAMPS
# -----------------------------
def afficher_zone(event=None):
    for widget in zone.winfo_children():
        widget.destroy()

    choix = menu_var.get()

    if choix == "Mètres → Kilomètres":
        tk.Label(zone, text="Mètres :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            m = float(entry1.get())
            res = utils.metres_vers_km(m)
            result_label.config(text=f"{res} km")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Kilomètres → Mètres":
        tk.Label(zone, text="Kilomètres :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            km = float(entry1.get())
            res = utils.km_vers_metres(km)
            result_label.config(text=f"{res} m")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Celsius → Fahrenheit":
        tk.Label(zone, text="°C :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            c = float(entry1.get())
            res = utils.celsius_vers_fahrenheit(c)
            result_label.config(text=f"{res} °F")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Fahrenheit → Celsius":
        tk.Label(zone, text="°F :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            f = float(entry1.get())
            res = utils.fahrenheit_vers_celsius(f)
            result_label.config(text=f"{res} °C")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Euros → Dollars":
        tk.Label(zone, text="Euros :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            e = float(entry1.get())
            res = utils.euros_vers_dollars(e)
            result_label.config(text=f"{res} $")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Dollars → Euros":
        tk.Label(zone, text="Dollars :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            d = float(entry1.get())
            res = utils.dollars_vers_euros(d)
            result_label.config(text=f"{res} €")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Secondes → Minutes":
        tk.Label(zone, text="Secondes :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            s = float(entry1.get())
            res = utils.secondes_vers_minutes(s)
            result_label.config(text=f"{res} min")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Minutes → Secondes":
        tk.Label(zone, text="Minutes :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            m = float(entry1.get())
            res = utils.minutes_vers_secondes(m)
            result_label.config(text=f"{res} s")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Kilogrammes → Grammes":
        tk.Label(zone, text="Kilogrammes :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            kg = float(entry1.get())
            res = utils.kg_vers_g(kg)
            result_label.config(text=f"{res} g")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)

    elif choix == "Grammes → Kilogrammes":
        tk.Label(zone, text="Grammes :").pack()
        entry1 = tk.Entry(zone)
        entry1.pack()

        def calcul():
            g = float(entry1.get())
            res = utils.g_vers_kg(g)
            result_label.config(text=f"{res} kg")

        tk.Button(zone, text="Calculer", command=calcul).pack(pady=5)


# -----------------------------
#   MENU DÉROULANT
# -----------------------------
menu_var = tk.StringVar()
menu = ttk.Combobox(root, textvariable=menu_var, state="readonly")
menu["values"] = [
    "Mètres → Kilomètres",
    "Kilomètres → Mètres",
    "Celsius → Fahrenheit",
    "Fahrenheit → Celsius",
    "Euros → Dollars",
    "Dollars → Euros",
    "Secondes → Minutes",
    "Minutes → Secondes",
    "Kilogrammes → Grammes",
    "Grammes → Kilogrammes"
]
menu.pack(pady=10)
menu.bind("<<ComboboxSelected>>", afficher_zone)

# -----------------------------
#   LANCEMENT
# -----------------------------
root.mainloop()
