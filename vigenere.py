# Implementare Vigenère pentru alfabetul românesc (31 litere)

ALFABET = "AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ"

def index_litera(litera):
    """Returnează indicele literei în alfabet, -1 dacă nu există"""
    try:
        return ALFABET.index(litera.upper())
    except ValueError:
        return -1

def validare_text(text):
    """Verifică dacă textul conține doar caractere permise"""
    for ch in text:
        if ch.upper() not in ALFABET and ch != " ":
            return False
    return True

def extinde_cheia(cheie, lungime):
    """Extinde cheia până la lungimea textului"""
    repetari = (lungime // len(cheie)) + 1
    return (cheie * repetari)[:lungime]

def criptare_vigenere(text, cheie):
    text = text.replace(" ", "").upper()
    cheie = cheie.upper()
    cheie_extinsa = extinde_cheia(cheie, len(text))
    rezultat = ""

    for i in range(len(text)):
        m = index_litera(text[i])
        k = index_litera(cheie_extinsa[i])
        if m == -1 or k == -1:
            continue
        c = (m + k) % len(ALFABET)
        rezultat += ALFABET[c]
    return rezultat

def decriptare_vigenere(text, cheie):
    text = text.replace(" ", "").upper()
    cheie = cheie.upper()
    cheie_extinsa = extinde_cheia(cheie, len(text))
    rezultat = ""

    for i in range(len(text)):
        c = index_litera(text[i])
        k = index_litera(cheie_extinsa[i])
        if c == -1 or k == -1:
            continue
        m = (c - k) % len(ALFABET)
        rezultat += ALFABET[m]
    return rezultat

def main():
    print("=== CIFRUL VIGENÈRE (ROMÂNĂ, 31 LITERE) ===")
    operatie = input("Alege operația (1=Criptare, 2=Decriptare): ").strip()

    cheie = input("Introdu cheia (minim 7 caractere): ").strip()
    if len(cheie) < 7:
        print("❌ Cheia este prea scurtă! Trebuie să aibă minim 7 caractere.")
        return

    mesaj = input("Introdu mesajul: ").strip()
    if not validare_text(mesaj):
        print("❌ Text invalid! Folosește doar litere din alfabetul românesc.")
        return

    if operatie == "1":
        rezultat = criptare_vigenere(mesaj, cheie)
        print("\n🔒 Criptograma obținută:")
    elif operatie == "2":
        rezultat = decriptare_vigenere(mesaj, cheie)
        print("\n🔓 Mesajul decriptat:")
    else:
        print("❌ Opțiune invalidă!")
        return

    print(rezultat)

if __name__ == "__main__":
    main()
