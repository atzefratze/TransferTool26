import os
import json

# ---------------------------
# Pfade zu JSON-Dateien
# ---------------------------
ORDNER = os.path.dirname(os.path.abspath(__file__))
TRANSFER_DATEI = os.path.join(ORDNER, "transferliste.json")
VERKAEUFE_DATEI = os.path.join(ORDNER, "verkaeufe.json")

# ---------------------------
# Daten beim Start laden
# ---------------------------

# Transferliste
if os.path.exists(TRANSFER_DATEI):
    try:
        with open(TRANSFER_DATEI, "r", encoding="utf-8") as f:
            transferliste = json.load(f)
            if not isinstance(transferliste, list):
                transferliste = []
    except json.JSONDecodeError:
        transferliste = []
else:
    transferliste = []

# Gewinne
if os.path.exists(VERKAEUFE_DATEI):
    try:
        with open(VERKAEUFE_DATEI, "r", encoding="utf-8") as f:
            verkaeufe = json.load(f)
            if not isinstance(verkaeufe, list):
                verkaeufe = []
    except json.JSONDecodeError:
        verkaeufe = []
else:
    verkaeufe = []

# ---------------------------
# Speicherfunktionen
# ---------------------------

def speichere_transferliste():
    with open(TRANSFER_DATEI, "w", encoding="utf-8") as f:
        json.dump(transferliste, f, ensure_ascii=False, indent=2)

def speichere_verkaeufe():
    with open(VERKAEUFE_DATEI, "w", encoding="utf-8") as f:
        json.dump(verkaeufe, f, ensure_ascii=False, indent=2)

# ---------------------------
# Transferliste Funktionen
# ---------------------------

def spieler_hinzufuegen():
    name = input("Spielername: ").strip()
    if not name:
        print("Ungültiger Name.")
        return

    try:
        einkaufspreis = float(input("Einkaufspreis (EK): "))
        verkaufspreis = float(input("Verkaufspreis (VK): "))
    except ValueError:
        print("Ungültiger Preis.")
        return

    transferliste.append({
        "name": name,
        "ek_preis": einkaufspreis,
        "preis": verkaufspreis
    })
    speichere_transferliste()
    print(f"{name} wurde zur Transferliste hinzugefügt.")

def zeige_transferliste():
    if not transferliste:
        print("Die Transferliste ist leer.")
        return

    print("\n--- Transferliste ---")
    print(f"{'Nr.':<4} {'Name':<20} {'EK':>8} {'VK':>8}")
    print("-" * 42)

    for i, s in enumerate(transferliste, start=1):
        name = s.get('name', 'Unbekannt')
        ek_preis = s.get('ek_preis', 0)
        vk_preis = s.get('preis', 0)

        # Versuche int-Konvertierung, falls möglich
        try:
            ek_preis = int(float(ek_preis))
        except (ValueError, TypeError):
            ek_preis = 0

        try:
            vk_preis = int(float(vk_preis))
        except (ValueError, TypeError):
            vk_preis = 0

        print(f"{i:<4} {name:<20} {ek_preis:>8} {vk_preis:>8}")



def spieler_bearbeiten():
    zeige_transferliste()
    if not transferliste:
        return
    try:
        idx = int(input("Welche Nummer willst du bearbeiten? ")) - 1
        if 0 <= idx < len(transferliste):
            spieler = transferliste[idx]
            neuer_name = input(f"Neuer Name ({spieler['name']}): ").strip()
            if neuer_name:
                spieler['name'] = neuer_name
            try:
                neuer_ek = input(f"Neuer EK ({spieler['ek_preis']}): ").strip()
                if neuer_ek:
                    spieler['ek_preis'] = float(neuer_ek)
                neuer_vk = input(f"Neuer VK ({spieler['preis']}): ").strip()
                if neuer_vk:
                    spieler['preis'] = float(neuer_vk)
            except ValueError:
                print("Ungültiger Preis, Wert bleibt unverändert.")
            speichere_transferliste()
            print("Spieler wurde aktualisiert.")
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

def spieler_loeschen():
    zeige_transferliste()
    if not transferliste:
        return
    try:
        idx = int(input("Welche Nummer willst du löschen? ")) - 1
        if 0 <= idx < len(transferliste):
            entfernt = transferliste.pop(idx)
            speichere_transferliste()
            print(f"{entfernt['name']} wurde gelöscht.")
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

# ---------------------------
# Verkaufen Funktionen
# ---------------------------

#Spieler verkaufen
def verkaufter_spieler():
    zeige_transferliste()
    if not transferliste:
        return
    try:
        idx = int(input("Welche Nummer wurde verkauft? ")) - 1
        if 0 <= idx < len(transferliste):
            spieler = transferliste[idx]
            vk_preis = spieler['preis']
            einkaufspreis = spieler['ek_preis']

            # Steuer + Gewinn berechnen
            steuer = int(round(vk_preis * 0.05))
            netto = int(round(vk_preis - einkaufspreis - steuer))

            print(f"Verkauf von {spieler['name']} zum VK {vk_preis} | EK {einkaufspreis}")
            print(f"Steuer: {steuer} | Nettogewinn: {netto}")

            # Gewinn speichern
            verkaeufe.append({
                "spieler": spieler['name'],
                "ek_preis": einkaufspreis,
                "vk_preis": vk_preis,
                "steuer": steuer,
                "netto": netto
            })
            speichere_verkaeufe()
            print(f"Verkauf von {spieler['name']} wurde gespeichert.")

            # Spieler aus Transferliste entfernen oder Preise aktualisieren
            loeschen = input("Spieler aus Transferliste entfernen? (j/n): ").strip().lower()
            if loeschen == "j":
                transferliste.pop(idx)
                print(f"{spieler['name']} wurde aus der Transferliste entfernt.")
            else:
                try:
                    neuer_ek = float(input(f"Neuer EK ({spieler['ek_preis']}): ").strip())
                    neuer_vk = float(input(f"Neuer VK ({spieler['preis']}): ").strip())
                    spieler['ek_preis'] = neuer_ek
                    spieler['preis'] = neuer_vk
                    print(f"{spieler['name']} wurde mit neuen Preisen aktualisiert.")
                except ValueError:
                    print("Ungültige Eingabe. Preise bleiben unverändert.")
            speichere_transferliste()
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

#Verkauf bearbeiten
def verkauf_bearbeiten():
    zeige_verkaeufe()
    if not verkaeufe:
        return

    try:
        idx = int(input("Welche Nummer willst du bearbeiten? ")) - 1
        if 0 <= idx < len(verkaeufe):
            eintrag = verkaeufe[idx]
            print(f"Aktueller Verkauf: {eintrag['spieler']} | EK: {eintrag['ek_preis']} | VK: {eintrag['vk_preis']}")

            # EK ändern
            neuer_ek = input(f"Neuer EK ({eintrag['ek_preis']}): ").strip()
            if neuer_ek:
                try:
                    eintrag['ek_preis'] = int(neuer_ek)
                except ValueError:
                    print("Ungültiger Wert, EK bleibt unverändert.")

            # VK ändern
            neuer_vk = input(f"Neuer VK ({eintrag['vk_preis']}): ").strip()
            if neuer_vk:
                try:
                    eintrag['vk_preis'] = int(neuer_vk)
                except ValueError:
                    print("Ungültiger Wert, VK bleibt unverändert.")

            # Steuer + Gewinn neu berechnen
            eintrag['steuer'] = int(round(eintrag['vk_preis'] * 0.05))
            eintrag['netto'] = int(eintrag['vk_preis'] - eintrag['ek_preis'] - eintrag['steuer'])

            speichere_verkaeufe()
            print(f"Verkauf von {eintrag['spieler']} wurde aktualisiert.")
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

#Verkauf löschen
def verkauf_loeschen():
    zeige_verkaeufe()
    if not verkaeufe:
        return

    try:
        idx = int(input("Welche Nummer willst du löschen? ")) - 1
        if 0 <= idx < len(verkaeufe):
            entfernt = verkaeufe.pop(idx)
            speichere_verkaeufe()
            print(f"Verkauf von {entfernt['spieler']} wurde gelöscht.")
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

# ---------------------------
# Gewinne / Gesamtprofit
# ---------------------------
def zeige_verkaeufe():
    if not verkaeufe:
        print("Keine Verkäufe vorhanden.")
        return
    print("\n--- Alle Verkäufe ---")
    print(f"{'Nr.':<4} {'Spieler':<20} {'EK':>8} {'VK':>8} {'Steuer':>8} {'Gewinn':>8}")
    print("-" * 60)
    
    gesamt = 0
    for i, e in enumerate(verkaeufe, start=1):
        print(f"{i:<4} {e['spieler']:<20} {int(e['ek_preis']):>8} {int(e['vk_preis']):>8} {int(e['steuer']):>8} {int(e['netto']):>8}")
        gesamt += int(e['netto'])
    
    print("-" * 60)
    print(f"{'':<4} {'Gesamtprofit':<20} {'':>8} {'':>8} {'':>8} {gesamt:>8}")
    
def verkauf_loeschen():
    zeige_verkaeufe()
    if not verkaeufe:
        return
    try:
        idx = int(input("Welche Nummer willst du löschen? ")) - 1
        if 0 <= idx < len(verkaeufe):
            entfernt = verkaeufe.pop(idx)
            speichere_verkaeufe()
            print(f"Verkauf von {entfernt['spieler']} wurde gelöscht.")
        else:
            print("Ungültige Nummer.")
    except ValueError:
        print("Bitte eine Zahl eingeben.")

# ---------------------------
# Menüs
# ---------------------------
def transferliste_menu():
    while True:
        print("\n--- Transferliste Menü ---")
        print("1. Spieler hinzufügen")
        print("2. Spieler bearbeiten")
        print("3. Spieler löschen")
        print("4. Alle Spieler anzeigen")
        print("5. Verkaufter Spieler")
        print("6. Verkäufe anzeigen")
        print("7. Zurück zum Hauptmenü")

        choice = input("Wähle eine Option: ").strip()
        if choice == "1":
            spieler_hinzufuegen()
        elif choice == "2":
            spieler_bearbeiten()
        elif choice == "3":
            spieler_loeschen()
        elif choice == "4":
            zeige_transferliste()
        elif choice == "5":
            verkaufter_spieler()
        elif choice == "6":  # Verkäufe anzeigen
            while True:
                zeige_verkaeufe()
                print("\nOptionen:")
                print("1. Verkauf bearbeiten")
                print("2. Verkauf löschen")
                print("3. Zurück")
                sub_choice = input("Wähle eine Option: ").strip()
                if sub_choice == "1":
                    verkauf_bearbeiten()
                elif sub_choice == "2":
                    verkauf_loeschen()
                elif sub_choice == "3":
                    break
                else:
                    print("Ungültige Eingabe!")
        elif choice == "7":
            main_menu()
        
        else:
            print("Ungültige Eingabe! Bitte Zahl zwischen 1-7 eingeben")

def main_menu():
    while True:
        print("\n--- Hauptmenü ---")
        print("1. Steuer/Gewinn berechnen")
        print("2. Transferliste")
        print("3. Beenden")

        choice = input("Wähle eine Option: ").strip()
        if choice == "1":
            # Steuerberechnung ohne Transferliste
            try:
                vk = float(input("Verkaufspreis (VK): "))
                ek_input = input("Einkaufspreis (optional, leer=0): ").strip()
                ek = float(ek_input) if ek_input else 0
            except ValueError:
                print("Ungültige Eingabe.")
                continue
            steuer = int(round(vk * 0.05))
            netto = int(round(vk - ek - steuer))
            print(f"Steuer: {steuer} | Nettogewinn: {netto}")
        elif choice == "2":
            transferliste_menu()
        elif choice == "3":
            print("Programm beendet.")
            break
        else:
            print("Ungültige Eingabe! Bitte 1–3 wählen.")

# ---------------------------
# Programmstart
# ---------------------------
if __name__ == "__main__":
    main_menu()
