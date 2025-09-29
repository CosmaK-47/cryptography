# Lucrare de laborator nr. 1 — Cifrul Cezar (Python, A–Z) și Cezar + Permutare

**Student:** _Usurelu Cosmin_  
**Disciplina:** Criptografie — Lab 1  
**Data:** _29.09.25_

---

## 1. Obiective
- Implementarea **Cifrului Cezar** pentru alfabetul englez (A–Z) folosind **codificare explicită** A→0,…,Z→25 (fără aritmetică ASCII/Unicode).
- Validarea cheii **k₁ ∈ [1,25]** și a mesajelor formate doar din **litere A–Z** (majuscule), cu eliminarea spațiilor.
- Implementarea variantei **Cezar + permutare** cu a doua cheie **k₂** (doar litere, lungime **≥ 7**) pentru generarea alfabetului permutat.
- Oferirea unei **interfețe de utilizator** prietenoase: **CLI** (subcomenzi) și **mod interactiv** (wizard).
- Opțional: verificarea **Sarcinii 1.3** — mesaj cu **7–10 litere** (fără spații).

---

## 2. Considerații teoretice

### 2.1. Alfabet și codificare
Se lucrează pe alfabetul \( \Sigma = \{A,\dots,Z\} \), \(|\Sigma| = 26\). Codificare:
\(\text{cod}(A)=0,\dots,\text{cod}(Z)=25\).

### 2.2. Cezar (bază)
Pentru cheie \(k_1 \in \{1,\dots,25\}\) și text \(x = x_0x_1\dots x_{m-1}\):
- **Criptare:** \( y_i = (x_i + k_1) \bmod 26 \)
- **Decriptare:** \( x_i = (y_i - k_1) \bmod 26 \)

### 2.3. Cezar + permutare (k₂)
Se construiește un alfabet permutat \(P\) din cuvântul‑cheie \(k_2\):
1) se elimină **duplicatele** păstrând prima apariție;
2) se **completează** cu literele lipsă din A–Z.  
   Transformarea Cezar se face **peste P** (se folosesc pozițiile din P).

---

## 3. Cerințe & Validări (implementate în Python)
- **Doar A–Z**: mesajul este convertit la **majuscule**, se **elimină spațiile**, orice alt caracter → **eroare**.
- **k₁ în [1,25]**: altă valoare → **eroare**.
- **k₂**: doar litere, **lungime ≥ 7**; altfel **eroare**.
- **Moduri**: `enc`(criptare) și `dec`(decriptare).
- **Sarcina 1.3**: opțional, se verifică (după normalizare) că lungimea mesajului este **7–10**.

---

## 4. Arhitectură & Funcții principale (Python)

- `ALPHABET` = listă cu `["A","B",...,"Z"]` și `ALPHABET_INDEX` (mapare literă→index).
- `normalize_message(s)` — majuscule, elimină spațiile, verifică `A..Z`.
- `validate_k1(k)` — verifică intervalul pentru k₁.
- `build_permuted_alphabet(k2)` — construiește alfabetul P din cuvânt‑cheie.
- `shift_index(i, k, n, direction)` — aritmetică modulară pe **indici** (nu pe coduri ASCII).
- `caesar_transform(text, k1, mode)` — Cezar pe alfabetul de bază.
- `caesar_perm_transform(text, k1, k2, mode)` — Cezar pe alfabetul **permutat P**.
- **Interfață**: subcomenzi `caesar` / `perm`; mod **interactiv** dacă nu se dau argumente.

**Complexitate**: timp **O(m)** (m = lungimea textului); memorie adițională **O(1)** (plus **O(26)** pentru P).

---

## 5. Utilizare (CLI & Interactiv)

### 5.1. CLI — exemple rapide
```bash
# Cezar simplu (enc/dec)
python caesar_lab.py caesar enc 3 "LilBaby"            # -> FLIUXOFHCDU
python caesar_lab.py caesar dec 3 "FLIUXOFHCDU"             # -> CIFRULCEZAR

# Cezar + permutare (k2 = cryptography), cu afișarea alfabetului P și Task 1.3
python caesar_lab.py perm enc 3 slaughter "UKUDGDS" --show-alpha --task13
python caesar_lab.py perm dec 3 slaughter "<LILBABY>" --show-alpha --task13
```

### 5.2. Mod interactiv
```text
python caesar_lab.py
# alegi: tip (caesar/perm), mod (enc/dec), k1, k2 (dacă e cazul), mesaj
# opțional: activezi Task 1.3; la perm apare alfabetul P generat
```

---

## 6. Teste reprezentative (Python)

| # | Chei (k₁, k₂) | Operație | Mesaj / Criptogramă | Rezultat așteptat | Observații |
|---|---------------|----------|---------------------|-------------------|------------|
| 1 | k₁=3 | enc | `Cifrul Cezar` | `FLIUXOFHCDU` | Spații eliminate, majuscule |
| 2 | k₁=3 | dec | `FLIUXOFHCDU` | `CIFRULCEZAR` | Inversă corectă |
| 3 | k₁=1, k₂=`SLAUGHTER` | enc | `SLAUGHTER` | `LAUGHTERB` | P începe cu `SLAUGHTER…` |
| 4 | k₁=1, k₂=`SLAUGHTER` | dec | `LAUGHTERB` | `SLAUGHTER` | Round‑trip valid |
| 5 | k₁=2, k₂=`LILBABY` | enc | `LILBABY` | `BABYCYD` | Exemplu din laborator |
| 6 | k₁=2, k₂=`LILBABY` | dec | `BABYCYD` | `LILBABY` | Cheile identice la dec |
| 7 | k₁=0 / 26 | enc/dec | `ANY` | **Eroare** | k₁ invalid (regulă 1.1) |
| 8 | k₂ scurt / cu non‑litere | perm | `TEST` | **Eroare** | Reguli 1.2 pentru k₂ |
| 9 | Task 1.3 activ | enc | `ABCDEFG` (7) | OK | Verifică [7,10] litere |

> Observație: pentru Sarcina 1.3, validarea se aplică **după normalizare** (spațiile eliminate, litere majuscule).

---

## 7. Limite & Discuții
- Cezar (și varianta cu permutare) sunt cifruri **monoalfabetice** — vulnerabile la **analiza frecvențelor** și atacuri brute‑force.
- Implementarea se limitează strict la **A–Z**, conform cerințelor; diacritice/simboluri sunt respinse.
- Modul interactiv reduce erorile de introducere, iar opțiunea `--show-alpha` ajută la verificarea concordanței între enc/dec.

---

## 8. Concluzii
- S-a realizat o implementare **Python** completă pentru **Cezar** și **Cezar + permutare**, cu validări stricte.
- Interfața **CLI + interactiv** facilitează testarea și demonstrarea cerințelor (inclusiv **Sarcina 1.3**).
- Exemplele de test demonstrează corectitudinea și respectarea tuturor restricțiilor din enunț.

---

## 9. Anexă: Pseudocod (Python-style)

### 9.1. Cezar (bază)
```
ALPH = [A..Z]; INDEX = map(ALPH)
normalize(M): upper, remove spaces, assert A..Z
shift(i,k): (i+k) mod 26  /  (i-k) mod 26
caesar(M,k,mode):
  M = normalize(M); assert 1<=k<=25
  S = ""
  for ch in M:
    i = INDEX[ch]
    j = shift(i,k) if mode=enc else shift(i,-k)
    S += ALPH[j]
  return S
```

### 9.2. Alfabet permutat
```
build_perm(k2):
  assert k2 letters only, len(k2) >= 7
  U = uppercase(k2)
  order = unique(U in order)
  for ch in ALPH:
    if ch not in order: order.append(ch)
  return order  # list len 26
```

---

## 10. Referințe (enunț laborator)
- Condiții 1.1, 1.2, 1.3 (alfabet A–Z, k₁ în [1,25], k₂ litere ≥7, mesaj 7–10 litere pentru exercițiul în perechi).
