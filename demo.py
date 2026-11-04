
# quick demo - encrypt some numbers, do math on them while encrypted, then decrypt
from params import N, Q, T, POLY_MOD
from scheme import keygen, encrypt, decrypt
from operations import add_plain, mul_plain, add_cipher

pk, sk = keygen(N, Q, POLY_MOD)

a = 73
b = 20
x = 7
y = 2   # keep this small!! bigger numbers can mess up decryption (noise)

ct1 = encrypt(pk, N, Q, T, POLY_MOD, a)
ct2 = encrypt(pk, N, Q, T, POLY_MOD, b)

# print the ciphertexts so you can see its just random looking numbers
print("ct1 (encrypts", a, "):")
print(ct1[0])
print(ct1[1])
print()
print("ct2 (encrypts", b, "):")
print(ct2[0])
print(ct2[1])
print()

res1 = add_plain(ct1, x, Q, T, POLY_MOD)
res2 = mul_plain(ct2, y, Q, T, POLY_MOD)
res3 = add_cipher(ct1, ct2, Q, POLY_MOD)

print("results:")
print(a, "+", x, "=", decrypt(sk, N, Q, T, POLY_MOD, res1), " should be", (a+x) % T)
print(b, "*", y, "=", decrypt(sk, N, Q, T, POLY_MOD, res2), " should be", (b*y) % T)
print(a, "+", b, "=", decrypt(sk, N, Q, T, POLY_MOD, res3), " should be", (a+b) % T)