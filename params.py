#params.py 

import numpy as np 

# The parameters for generating random polynomials, the public and private key pairs, and making the calculations 

#Size - the degree of the polynomial or the number of coefficients. Larger degrees = better security, larger computation times and larger key sizes. Needs to match poly_mod
N = 4 #4th degree polynomial 

#The space allocated for encrypted messages. This needs to be much larger than the number of messages you can encrypt to help account for noise. 
Q = 2**15 

#The number of messages you can encrypt
T = 2**8 

#The maximum degree of a polynomial. Larger degrees = better security, larger computation times and larger key sizes. Needs to match the size
POLY_MOD = np.array([1,0,0,0,1]) #4th degree polynomial
