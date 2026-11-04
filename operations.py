# operations on encrypted numbers 
# add_plain + mul_plain are based on the openmined article (Benaissa 2020)
# add_cipher is the one we added ourselves
import numpy as np
from poly_utils import polyadd, polymul


def add_plain(ct, pt, q, t, poly_mod):
    # adds a normal number to an encrypted one
    # only ct0 changes, and it doesnt add any noise which is nice
    n = len(poly_mod) - 1
    m = np.array([pt] + [0]*(n-1), dtype=np.int64) % t   # turn the int into a poly
    delta = q//t
    new_ct0 = polyadd(ct[0], delta*m % q, q, poly_mod)
    return (new_ct0, ct[1])


def mul_plain(ct, pt, q, t, poly_mod):
    # multiply encrypted num by a normal number
    # have to do BOTH parts or decryption breaks (see article)
    # noise gets bigger by about pt so dont use big numbers
    n = len(poly_mod) - 1
    m = np.array([pt] + [0]*(n-1), dtype=np.int64) % t
    c0 = polymul(ct[0], m, q, poly_mod)
    c1 = polymul(ct[1], m, q, poly_mod)
    return (c0, c1)


def add_cipher(ct_a, ct_b, q, poly_mod):
    # add two encrypted numbers together, just add the parts
    # the noise from both adds up tho
    return (polyadd(ct_a[0], ct_b[0], q, poly_mod), polyadd(ct_a[1], ct_b[1], q, poly_mod))