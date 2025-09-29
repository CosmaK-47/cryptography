from typing import List

ALPHABET: List[str] = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
ALPHABET_INDEX = {ch: i for i, ch in enumerate(ALPHABET)}


def normalize_message(s: str) -> str:
    # Uppercase, elimină spațiile, respinge orice non A..Z
    cleaned = []
    for ch in s.upper():
        if ch == ' ':
            continue
        if 'A' <= ch <= 'Z':
            cleaned.append(ch)
        else:
            raise ValueError("Mesajul poate conține doar litere A..Z și spații (spațiile se elimină).")
    return "".join(cleaned)


def validate_k1(k: int) -> None:
    if not (1 <= k <= 25):
        raise ValueError("Cheia k1 trebuie să fie între 1 și 25.")


def build_permuted_alphabet(key2: str) -> List[str]:
    # k2: doar litere, lungime ≥ 7; elimină duplicate, apoi completează cu restul A..Z
    if not key2 or len(key2) < 7:
        raise ValueError("Cheia k2 (cuvânt-cheie) trebuie să conțină cel puțin 7 litere.")
    key2 = key2.upper()
    if not all('A' <= ch <= 'Z' for ch in key2):
        raise ValueError("Cheia k2 poate conține doar litere ale alfabetului latin (A..Z).")

    seen = set()
    order = []
    for ch in key2:
        if ch not in seen:
            seen.add(ch)
            order.append(ch)
    for ch in ALPHABET:
        if ch not in seen:
            order.append(ch)
    return order


def shift_index(idx: int, k: int, n: int = 26, direction: str = "enc") -> int:
    return (idx + k) % n if direction == "enc" else (idx - k) % n


def caesar_transform(text: str, k: int, mode: str = "enc") -> str:
    validate_k1(k)
    text_n = normalize_message(text)
    out = []
    for ch in text_n:
        i = ALPHABET_INDEX[ch]
        j = shift_index(i, k, 26, "enc" if mode == "enc" else "dec")
        out.append(ALPHABET[j])
    return "".join(out)


def caesar_perm_transform(text: str, k1: int, k2: str, mode: str = "enc"):
    validate_k1(k1)
    text_n = normalize_message(text)
    perm = build_permuted_alphabet(k2)
    P_INDEX = {ch: i for i, ch in enumerate(perm)}
    out = []
    if mode == "enc":
        for ch in text_n:
            i = P_INDEX[ch]
            j = shift_index(i, k1, 26, "enc")
            out.append(perm[j])
    else:
        for ch in text_n:
            i = P_INDEX[ch]
            j = shift_index(i, k1, 26, "dec")
            out.append(perm[j])
    return "".join(out), "".join(perm)


def run_interactive():
    print("=== Lab 1: Cifrul Cezar (A..Z) ===")
    print("Alege tipul: 1) caesar  2) perm")
    t = input("tip [1/2]: ").strip()
    kind = "caesar" if t == "1" else "perm"

    mode = input("mod [enc/dec]: ").strip().lower()
    if mode not in ("enc", "dec"):
        print("Mod invalid. Folosește enc sau dec.")
        return

    try:
        k1 = int(input("k1 (1..25): ").strip())
    except ValueError:
        print("k1 trebuie să fie număr între 1 și 25.")
        return

    enforce_task13 = input("Activezi modul 'Task 1.3' (mesaj 7..10 litere)? [y/N]: ").strip().lower() == 'y'
    k2 = None
    if kind == "perm":
        k2 = input("k2 (cuvânt-cheie, >=7 litere): ").strip()

    msg = input("Mesaj: ").strip()

    try:
        if enforce_task13:
            norm = normalize_message(msg)
            if not (7 <= len(norm) <= 10):
                raise ValueError(f"Task 1.3: mesajul trebuie să aibă între 7 și 10 litere (ai {len(norm)}).")

        if kind == "caesar":
            print("Rezultat:", caesar_transform(msg, k1, mode))
        else:
            res, perm = caesar_perm_transform(msg, k1, k2, mode)
            print("Alfabet permutat:", perm)
            print("Rezultat:", res)
    except Exception as e:
        print("Eroare:", e)


def main():
    import argparse, sys
    parser = argparse.ArgumentParser(description="Lab 1: Caesar și Caesar+Permutare (A..Z only).")
    sub = parser.add_subparsers(dest="cmd")

    # Subcomandă: caesar
    p1 = sub.add_parser("caesar", help="Cifrul Cezar simplu")
    p1.add_argument("mode", choices=["enc", "dec"], help="enc (criptare) sau dec (decriptare)")
    p1.add_argument("k1", type=int, help="Cheia k1 între 1..25")
    p1.add_argument("message", help="Mesajul (vor fi păstrate doar literele, spațiile se elimină)")
    p1.add_argument("--task13", action="store_true", help="Aplică regula 7..10 litere (Sarcina 1.3).")

    # Subcomandă: perm
    p2 = sub.add_parser("perm", help="Cezar + permutare (cuvânt-cheie)")
    p2.add_argument("mode", choices=["enc", "dec"], help="enc (criptare) sau dec (decriptare)")
    p2.add_argument("k1", type=int, help="Cheia k1 între 1..25")
    p2.add_argument("k2", help="Cuvânt-cheie (doar litere, lungime ≥ 7)")
    p2.add_argument("message", help="Mesajul (vor fi păstrate doar literele, spațiile se elimină)")
    p2.add_argument("--task13", action="store_true", help="Aplică regula 7..10 litere (Sarcina 1.3).")
    p2.add_argument("--show-alpha", action="store_true", help="Afișează alfabetul permutat.")

    # Fără argumente -> meniu interactiv
    if len(sys.argv) == 1:
        run_interactive()
        return

    args = parser.parse_args()
    try:
        if args.cmd == "caesar":
            if args.task13:
                norm = normalize_message(args.message)
                if not (7 <= len(norm) <= 10):
                    raise ValueError(f"Task 1.3: mesajul trebuie să aibă între 7 și 10 litere (ai {len(norm)}).")
            print(caesar_transform(args.message, args.k1, args.mode))

        elif args.cmd == "perm":
            if args.task13:
                norm = normalize_message(args.message)
                if not (7 <= len(norm) <= 10):
                    raise ValueError(f"Task 1.3: mesajul trebuie să aibă între 7 și 10 litere (ai {len(norm)}).")
            res, perm = caesar_perm_transform(args.message, args.k1, args.k2, args.mode)
            if args.show_alpha:
                print("Alfabet permutat:", perm)
            print(res)

        else:
            run_interactive()
    except Exception as e:
        print(f"Eroare: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
