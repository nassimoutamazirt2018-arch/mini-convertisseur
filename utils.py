# 1. Mètres ↔ Kilomètres
def metres_vers_km(m):
    return m / 1000

def km_vers_metres(km):
    return km * 1000


# 2. Celsius ↔ Fahrenheit
def celsius_vers_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_vers_celsius(f):
    return (f - 32) * 5/9


# 3. Euros ↔ Dollars (taux fixe pour l'exercice)
TAUX_EURO_DOLLAR = 1.18  # tu peux changer plus tard

def euros_vers_dollars(e):
    return e * TAUX_EURO_DOLLAR

def dollars_vers_euros(d):
    return d / TAUX_EURO_DOLLAR


# 4. Secondes ↔ Minutes
def secondes_vers_minutes(s):
    return s / 60

def minutes_vers_secondes(m):
    return m * 60


# 5. Kilogrammes ↔ Grammes
def kg_vers_g(kg):
    return kg * 1000

def g_vers_kg(g):
    return g / 1000
