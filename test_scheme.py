# tests!! run with: pytest -v test_scheme.py
# basically every test is encrypt -> do something -> decrypt -> check it matches normal math
# encryption is random so most tests loop a bunch of times w/ new keys
import random
import numpy as np
import pytest

from params import N, Q, T, POLY_MOD
from scheme import keygen, encrypt, decrypt
from operations import add_plain, mul_plain, add_cipher

TRIALS = 50


@pytest.fixture
def keys():
    return keygen(N, Q, POLY_MOD)

def enc(pk, m):
    return encrypt(pk, N, Q, T, POLY_MOD, m)

def dec(sk, ct):
    return decrypt(sk, N, Q, T, POLY_MOD, ct)


# basic stuff

def test_round_trip():
    # encrypt then decrypt should give the same number back
    for i in range(TRIALS):
        pk, sk = keygen(N, Q, POLY_MOD)
        m = random.randrange(T)
        assert dec(sk, enc(pk, m)) == m

def test_same_number_diff_ciphertext(keys):
    # encrypting 42 twice should look different each time
    pk, sk = keys
    c1 = enc(pk, 42)
    c2 = enc(pk, 42)
    assert not np.array_equal(c1[0], c2[0])


# the operations

def test_add_plain():
    for i in range(TRIALS):
        pk, sk = keygen(N, Q, POLY_MOD)
        a = random.randrange(T)
        b = random.randrange(T)
        ct = add_plain(enc(pk, a), b, Q, T, POLY_MOD)
        assert dec(sk, ct) == (a+b) % T

def test_mul_plain():
    # only going up to 2 here, 3+ fails sometimes bc of noise
    for i in range(TRIALS):
        pk, sk = keygen(N, Q, POLY_MOD)
        a = random.randrange(T)
        k = random.randint(0, 2)
        ct = mul_plain(enc(pk, a), k, Q, T, POLY_MOD)
        assert dec(sk, ct) == (a*k) % T

def test_add_cipher():
    for i in range(TRIALS):
        pk, sk = keygen(N, Q, POLY_MOD)
        a = random.randrange(T)
        b = random.randrange(T)
        ct = add_cipher(enc(pk, a), enc(pk, b), Q, POLY_MOD)
        assert dec(sk, ct) == (a+b) % T

def test_lots_of_add_plain(keys):
    # add_plain doesnt add noise so 100 in a row should still work
    pk, sk = keys
    ct = enc(pk, 0)
    total = 0
    for i in range(100):
        b = random.randrange(T)
        ct = add_plain(ct, b, Q, T, POLY_MOD)
        total = (total + b) % T
    assert dec(sk, ct) == total


# edge cases

def test_wraparound(keys):
    # everything is mod 256 so 200+100 wraps to 44
    pk, sk = keys
    ct = add_plain(enc(pk, 200), 100, Q, T, POLY_MOD)
    assert dec(sk, ct) == 44

def test_times_0_and_1(keys):
    pk, sk = keys
    ct = enc(pk, 99)
    assert dec(sk, mul_plain(ct, 0, Q, T, POLY_MOD)) == 0
    assert dec(sk, mul_plain(ct, 1, Q, T, POLY_MOD)) == 99

def test_wrong_key():
    # a different secret key shouldnt be able to decrypt
    # (random guess gets it right 1/256 times so allow a couple)
    pk, sk = keygen(N, Q, POLY_MOD)
    pk2, sk2 = keygen(N, Q, POLY_MOD)
    wrong = 0
    for i in range(20):
        if dec(sk2, enc(pk, 123)) != 123:
            wrong += 1
    assert wrong >= 18
