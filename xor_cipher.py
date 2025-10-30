import random
texto = "Hola querido amigo"
llave = ''.join(str(random.randint(0, 1)) for _ in texto)
cifrado = ''.join(chr(ord(texto[i]) ^ ord(llave[i])) for i in range(len(texto)))
print(f"Llave: {llave}\nCifrado: {cifrado}\nDescifrado: {''.join(chr(ord(cifrado[i]) ^ ord(llave[i])) for i in range(len(cifrado)))}")
