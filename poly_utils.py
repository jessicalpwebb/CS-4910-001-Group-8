# poly_utils.py 
# helper functions for adding and multiplying polynomials

import numpy as np 
from numpy.polynomial import polynomial as poly 

#adds 2 polynomials together
# x = first polynomial to be added (send as an array of its coefficents ordered smallest degree to largest degree)
# y = second polynomial to be added (send as an array of its coeffients ordered smallest degree to largest degree) 
# cmod = coeffient modulus or the range which the coefficents for each term need to be within. This helps balance security, reliable decryption, and speed. 
# poly_mod = polynomial modulus or the maximum degree of the polynomials. Larger degrees = better security, larger computation times and larger key sizes Represented by an array of coefficents ordered smallest degree to largest degree 
def polyadd(x, y, cmod, poly_mod): 
    #returns the added polynomial as an array of its coeffients ordered smallest degree to largest degree
    return np.int64(np.round(poly.polydiv(poly.polyadd(x,y) % cmod, poly_mod)[1] % cmod)) 

#multiplys 2 polynomials together
# x = first polynomial to be added (send as an array of its coefficents ordered smallest degree to largest degree) 
# y = second polynomial to be added (send as an array of its coefficents ordered smallest degree to largest degree) 
# cmod = coeffient modulus or the range which the coeffiecents for each term need to be within. This helps balance security, reliable decryption, and speed. 
# poly_mod = polynomial modulus or the maximum degree of the polynomials. Larger degrees = better secuirty, larger computation times and larger key sizes. Represented by an array of coefficents ordered smallest degree to largest degree
def polymul(x, y, cmod, poly_mod): 
    #returns multiplied polynomial as an array of its coeffients ordered smallest degree to largest degree
    return np.int64(np.round(poly.polydiv(poly.polymul(x,y) % cmod, poly_mod)[1] % cmod)) 

