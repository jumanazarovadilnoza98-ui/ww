def AddRightDigit(son, raqam):
    # Masalan: son=12, raqam=3 => 12 * 10 + 3 = 123
    return son * 10 + raqam

# Sinov
K = 450
R = 7
print(f"Natija: {AddRightDigit(K, R)}")