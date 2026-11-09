#scheme.py
#functions for generating encryption keys, encrypting, and decrypting

import numpy as np
from poly_utils import polyadd, polymul

#Polynomial Generation - generates the polynomials used to generate the public and private key pair

#Generate a polynomial with binary (0, 1) coefficients
# size = degree of the polynomial or the number of coefficients. Larger degrees = better security, larger computation times and larger key sizes 
def gen_binary_poly(size): 
    #returns an array of randomly generated binary coefficients ordered smallest degree to largest degree 
    return np.random.randint(0,2,size, dtype=np.int64) 

#Generate a polynomial with coefficients within a set range 
# size = degree of the polynomial or the number of coefficients. Larger degrees = better security, larger computation times and larger key sizes. 
# cmod = coefficient modulus or the range which the coefficents for each term need to be within. This helps balance security, reliable decryption, and speed. 
def gen_uniform_poly(size, cmod): 
    #returns an array of randomly generated coefficients within the rang set by cmod ordered smallest degree to largest degree
    return np.random.randint(0, cmod, size, dtype=np.int64) 

#Generate a polynomial with coeffiecients sampled from a normal distribution bell curve and centered around zero 
# size = degree of the polynomial or the number of coefficients. Larger degrees = better security, larger computation times and larger key sizes.
def gen_normal_poly(size): 
    #returns an array of randomly generated coefficients sampled from a normal distribution bell curve and centered around zero ordered smallest degree to largest degree 
    return np.int64(np.random.normal(0,2,size=size))

#Key Generation - generating the public and private key pair for encryption and decryption 

#Generate public and private key pair 
# size = degree of the polynomials generated for the keys. Larger degrees = better security, larger computation times and larger key sizes. Should match the poly_mod 
# cmod = coefficient modulus or the range which the coefficents for each term need to be within
# poly_mod = polynomial modulus or the maximum degree of the polynomials. Larger degrees = better security, larger computation times and larger key sizes. Should match the size.  
def keygen(size, cmod, poly_mod): 
    #generate the private key as a randomly generated binary polynomial represented by an array of its coefficeints ordered smallest degree to largest degree
    privateKey = gen_binary_poly(size)

    #generate the random part of the public key as a randomly generated polynomial with coefficients within a set range represented by an array of its coefficeints ordered smallest degree to largest degree
    a = gen_uniform_poly(size, cmod)

    #generate the random noise added to the private key so that the private key cannot be derived from the public key as a randomly generated polynomial with coefficients sampled from normal distribution bell curve centered around zero represented by an array of its coefficients ordered smallest degree to largest degree 
    noise = gen_normal_poly(size)

    #generate the part of the public key that hides the private key as an array of coefficients ordered smallest degree to largest degree representing a polynomial calculated by multiplying the private key, the negative random part of the public key (a), the range the coefficients need to be within, and the size of the polynomial together. Then add the result to the negative noise of the public key, the range the coefficients need to be within, and the size of the polynomial together.
    b = polyadd(polymul(-a, privateKey, cmod, poly_mod), -noise, cmod, poly_mod)

    #return the public key as a tuple including the random part and the part that hides the private key and the private key 
    return (b,a), privateKey 

#The parts and peices of the above function are mathematically related by the following equation: b + a * privateKey = -e 

#Encryption - encrypt an integer using the public key  

#encrypt the plaintext integer 
# size = degree of the polynomials. Larger degree = better security, larger computation times and larger key sizes. Should match poly_mod 
# cipherMod = allocated space for an encrypted message. Must be significantly larger than plainMod
# plainMod = the range of messages you can encrypt. Must be significantly less that cipherMod 
# poly_mod = polynomial modulus or the maximum degree of the polynomials. Larger degree = better security, larger computation times and larger key sizes. Must match size. 
def encrypt(publicKey, size, cipherMod, plainMod, poly_mod, plaintext):
    #convert the plaintext integer into a plaintext polynomial represented as an array of its coefficients ordered by smallest degree to largest degree
    polyPlaintext = np.array([plaintext] + [0] * (size -1), dtype=np.int64) % plainMod 
    
    #Scale the plaintext to a larger number to account for noise and make sure that the decrypted message lands in the right spot 
    #calculate the scaling factor 
    scalingFactor = cipherMod // plainMod

    #scale the plaintext polynomial by the scaling factor 
    scaledPolyPlaintext = scalingFactor * polyPlaintext % cipherMod 

    #generate noise as two polynomials with random coefficients sampled from a normal distribution bell curve. Represented as an array of these coefficients ordered smallest degree to largest degree 
    noise1 = gen_normal_poly(size) 
    noise2 = gen_normal_poly(size) 

    #generate the random polynomial that decides which combination of b and a within the public key get used. Represented as an array of binary coefficients ordered smallest degree to largest degree
    u = gen_binary_poly(size) 
    
    #generate the encrypted message by multiplying together the part of the public key that hides the private key, the decision maker for deciding which combination of b and a get used, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. Add the result, the first generated noise polynomial, and the maximum degree of what will be the newly generated polynomial. Add that result to the scaled plaintext polynomial, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. The final result will be a polynomial represented as an array of its coefficients ordered smallest degree to largest degree. 
    messageCiphertext = polyadd(polyadd(polymul(publicKey[0], u, cipherMod, poly_mod), noise1, cipherMod, poly_mod), scaledPolyPlaintext, cipherMod, poly_mod) 

    #generate the encrypted message which reveals the decision maker for deciding which combination of b and a get used to create the encrypted message to someone with the private key by multiplying the random part of the public key, the decision maker for deciding which combination of b and a get used to create the encrypted message, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. Add the result to the second noise, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. The final result will be a polynomial represented as an array of its coefficients ordered smallest degree to largest degree.
    decisionCiphertext = polyadd(polymul(publicKey[1], u, cipherMod, poly_mod), noise2, cipherMod, poly_mod) 

    #return a tuple containing the generated ciphertexts
    return (messageCiphertext, decisionCiphertext) 

#Decrypt the encrypted message 
# size = degree of the polynomials. Larger degree = better security, larger computation times and larger key sizes. Should match with poly_mod 
# cipherMod = allocated space for an encrypted message. Must be significantly larger than plainMod 
# plainMod = the range of messages you can encrypt. Must be significantly less than cipherMod 
# poly_mod = polynomial modulus or the maximum degree of the polynomials. Larger degree = better security, larger computation times and larger key sizes. Must match size. 
def decrypt(privateKey, size, cipherMod, plainMod, poly_mod, ciphertext): 
    #decrypt the encrypted message by multiplying the ciphertext which contains the decision maker for which combination of b and a in the public key are used, the private key, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. Add the result to the ciphertext containing the encrypted message, the allocated space of the encrypted message, and the maximum degree of what will be the newly generated polynomial. The result will be a polynomial represented as an array of its coefficients ordered by smallest degree to largest degree
    scaledPlaintext = polyadd(polymul(ciphertext[1], privateKey, cipherMod, poly_mod), ciphertext[0], cipherMod, poly_mod) 

    #scale down the decrypted message to find the orginal polynomial 
    decrypted_poly = np.round(scaledPlaintext * plainMod / cipherMod) % plainMod

    #return the decrypted polynomial as an integer
    return int(decrypted_poly[0]) 


#test functions 
def main(): 
    #set variables to test on 
    size = 4 #4th degree polynomial
    cmod = 11 
    poly_mod = np.array([1,0,0,0,1]) #4th degree polynomial 
    cipherMod = 2**15 
    plaintextMod = 2**8 

    # generate the private and public key pair 
    publicKey, privateKey = keygen(size, cmod, poly_mod)
    print(f"publicKey = {publicKey}")
    print(f"privateKey = {privateKey}") 

    #encrypt integers
    encryptionTest1 = encrypt(publicKey, size, cipherMod, plaintextMod, poly_mod, 5) 
    encryptionTest2 = encrypt(publicKey, size, cipherMod, plaintextMod, poly_mod, 5) 

    #decrypt integers 
    decryptionTest1 = decrypt(privateKey, size, cipherMod, plaintextMod, poly_mod, encryptionTest1) 
    decryptionTest2 = decrypt(privateKey, size, cipherMod, plaintextMod, poly_mod, encryptionTest2) 

    print(f"encryptionTest1: {encryptionTest1}") 
    print(f"decryptionTest1: {decryptionTest1}") 

    print(f"encryptionTest2: {encryptionTest2}") 
    print(f"decryptionTest2: {decryptionTest2}") 


if __name__ == "__main__": 
    main()
