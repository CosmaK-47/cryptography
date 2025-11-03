# ================================================================
# Laboratory Work No. 4 — Block Ciphers. DES Algorithm (Hex Version)
# Author: Usurelu Cosmin (FAF-233)
# ================================================================

# ---------- Tables ----------
PC1 = [
    57,49,41,33,25,17,9,1,58,50,42,34,26,18,
    10,2,59,51,43,35,27,19,11,3,60,52,44,36,
    63,55,47,39,31,23,15,7,62,54,46,38,30,22,
    14,6,61,53,45,37,29,21,13,5,28,20,12,4
]

PC2 = [
    14,17,11,24,1,5,3,28,15,6,21,10,23,19,12,4,26,8,
    16,7,27,20,13,2,41,52,31,37,47,55,30,40,51,45,
    33,48,44,49,39,56,34,53,46,42,50,36,29,32
]

E_TABLE = [
    32,1,2,3,4,5,4,5,6,7,8,9,8,9,10,11,12,13,
    12,13,14,15,16,17,16,17,18,19,20,21,20,21,22,23,
    24,25,24,25,26,27,28,29,28,29,30,31,32,1
]

P = [
    16,7,20,21,29,12,28,17,1,15,23,26,5,18,31,10,
    2,8,24,14,32,27,3,9,19,13,30,6,22,11,4,25
]

SHIFT_SCHEDULE = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]

# ---------- S-Boxes ----------
S_BOXES = [
    # S1
    [[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
     [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
     [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
     [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],
    # S2
    [[15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
     [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
     [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
     [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],
    # S3
    [[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
     [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
     [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
     [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],
    # S4
    [[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
     [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
     [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
     [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],
    # S5
    [[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
     [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
     [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
     [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],
    # S6
    [[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
     [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
     [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
     [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],
    # S7
    [[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
     [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
     [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
     [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],
    # S8
    [[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
     [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
     [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
     [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]
]

# ---------- Helpers ----------
def hex_to_bin(h): return ''.join(format(int(h[i:i+2],16),'08b') for i in range(0,len(h),2))
def bin_to_hex(b): return hex(int(b,2))[2:].upper().zfill(len(b)//4)
def permute(block, table): return ''.join(block[i-1] for i in table)
def xor(a,b): return ''.join('1' if x!=y else '0' for x,y in zip(a,b))
def left_rotate(s,n): return s[n:]+s[:n]
def sbox_value(box,bits6):
    row=int(bits6[0]+bits6[-1],2); col=int(bits6[1:5],2)
    return format(box[row][col],'04b')

# ---------- Tasks ----------
def task_2_1_hex(key_hex):
    key_bin=hex_to_bin(key_hex)
    K_plus=permute(key_bin,PC1)
    print("\n[2.1] K+ =",bin_to_hex(K_plus))
    return K_plus

def task_2_2(K_plus,i):
    C,D=K_plus[:28],K_plus[28:]
    for r in range(i): C,D=left_rotate(C,SHIFT_SCHEDULE[r]),left_rotate(D,SHIFT_SCHEDULE[r])
    print(f"\n[2.2] C{i} =",bin_to_hex(C)," D{i} =",bin_to_hex(D))
    return C,D

def task_2_3(K_plus,i):
    C,D=task_2_2(K_plus,i)
    Ki=permute(C+D,PC2)
    print(f"\n[2.3] Round key K{i} =",bin_to_hex(Ki))
    return Ki

def task_2_5(K_plus):
    C,D=K_plus[:28],K_plus[28:]
    keys=[]
    for shift in SHIFT_SCHEDULE:
        C,D=left_rotate(C,shift),left_rotate(D,shift)
        keys.append(permute(C+D,PC2))
    print("\n[2.5] All 16 round keys (hex):")
    for i,k in enumerate(keys,1):
        print(f"   K{i:02d} =",bin_to_hex(k))
    return keys

def task_2_6(R_prev,K_i):
    E_R=permute(R_prev,E_TABLE)
    B=xor(E_R,K_i)
    groups=[B[i:i+6] for i in range(0,48,6)]
    print("\n[2.6] B1..B8:")
    for idx,g in enumerate(groups,1): print(f"   B{idx} =",bin_to_hex(g))
    return groups

def task_2_7(B_groups):
    out=''.join(sbox_value(S_BOXES[i],B_groups[i]) for i in range(8))
    print("\n[2.7] S-box output =",bin_to_hex(out))
    return out

def task_2_8(L_prev,R_prev,K_i):
    B_groups=task_2_6(R_prev,K_i)
    S_out=task_2_7(B_groups)
    P_out=permute(S_out,P)
    Ri=xor(L_prev,P_out)
    print("\n[2.8] R_i =",bin_to_hex(Ri))
    return Ri

def task_2_9(Bj,j):
    val=sbox_value(S_BOXES[j-1],Bj)
    print(f"\n[2.9] S{j}(B{j}) =",bin_to_hex(val))
    return val

def task_2_10(L_prev,S_output):
    P_out=permute(S_output,P)
    Ri=xor(L_prev,P_out)
    print("\n[2.10] R_i =",bin_to_hex(Ri))
    return Ri

def task_2_11(L16,R16):
    enc=R16+L16
    print("\n[2.11] Cipher block =",bin_to_hex(enc))
    return enc

# ---------- MAIN ----------
if __name__=="__main__":
    # Official FIPS test vectors
    key_hex="133457799BBCDFF1"
    msg_hex="0123456789ABCDEF"

    print("DES Laboratory (Hexadecimal Inputs)")
    print("Key =",key_hex)
    print("Plaintext =",msg_hex)

    K_plus=task_2_1_hex(key_hex)
    C1,D1=task_2_2(K_plus,1)
    K1=task_2_3(K_plus,1)
    all_keys=task_2_5(K_plus)

    R_prev=hex_to_bin("F0AAF0AA")
    L_prev=hex_to_bin("0F0F0F0F")

    B_groups=task_2_6(R_prev,K1)
    S_out=task_2_7(B_groups)
    Ri=task_2_8(L_prev,R_prev,K1)
    task_2_9(B_groups[0],1)
    task_2_10(L_prev,S_out)
    task_2_11(L16=Ri,R16=R_prev)
