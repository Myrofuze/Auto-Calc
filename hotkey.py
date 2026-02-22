"""
STARIZON CALC
Lance ce script en arrière-plan.
Tape && suivi d'un calcul puis =
Exemple : &&2+2= → devient 2+2=4
Les && sont supprimés, le calcul et le résultat restent visibles
"""

import keyboard
import math
import sys

buffer = ""
active = False

def evaluate(expr):
    try:
        # Fonctions math disponibles
        safe_dict = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        safe_dict.update({"abs": abs, "round": round, "int": int, "float": float})
        
        # Remplacements courants
        expr = expr.replace("x", "*").replace("X", "*").replace("^", "**").replace(",", ".")
        
        result = eval(expr, {"__builtins__": {}}, safe_dict)
        
        # Formatage du résultat
        if isinstance(result, float):
            if result == int(result):
                return str(int(result))
            else:
                return str(round(result, 6))
        return str(result)
    except:
        return None

def on_key(event):
    global buffer, active
    
    if event.event_type != "down":
        return
    
    name = event.name
    
    # Détection du déclencheur &&
    if name == "&":
        buffer += "&"
        if buffer == "&&":
            active = True
            buffer = ""
        elif not buffer.startswith("&"):
            buffer = ""
        return
    
    if not active:
        buffer = ""
        return
    
    # Fin du calcul sur =
    if name == "=" or name == "enter":
        if buffer.strip():
            result = evaluate(buffer.strip())
            if result is not None:
                # Supprime les 2 && du début (2 backspaces avant le calcul)
                # Le calcul fait len(buffer) caractères + 2 && = len(buffer)+2
                # On se positionne avant le calcul pour effacer les &&
                total_chars = len(buffer) + 2  # +2 pour &&
                # Envoie backspaces pour effacer && + calcul + =
                keyboard.send("backspace" ) # efface =
                for _ in range(len(buffer)):
                    keyboard.send("backspace")  # efface le calcul
                keyboard.send("backspace")  # efface &
                keyboard.send("backspace")  # efface &
                # Réécrit calcul=résultat sans les &&
                keyboard.write(buffer.strip() + "=" + result)
            else:
                keyboard.write("?")
        active = False
        buffer = ""
        return
    
    # Annulation sur Escape
    if name == "escape":
        active = False
        buffer = ""
        return
    
    # Backspace
    if name == "backspace":
        if buffer:
            buffer = buffer[:-1]
        return
    
    # Caractères valides pour un calcul
    if name == "space":
        buffer += " "
    elif len(name) == 1:
        buffer += name
    elif name == "decimal":
        buffer += "."

print("STARIZON CALC actif — tape &&[calcul]= pour calculer")
print("Exemples : &&2+2=  &&180*3.14=  &&sqrt(2)=  &&2**10=")
print("Ctrl+C pour quitter")

keyboard.hook(on_key)
keyboard.wait("ctrl+c")