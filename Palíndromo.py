def es_palindromo(texto):
    texto = texto.lower()
    limpio = ""
    for caracter in texto:
        if caracter != " ":
            limpio += caracter
    return limpio == limpio[::-1], limpio

# Entrada de datos
entrada = input("Ingrese una frase: ")

# Evaluación y desempaquetado de resultados
resultado, cadena_limpia = es_palindromo(entrada)

# Salida de resultados
if resultado:
    print("Es un palíndromo")
else:
    print("No es palíndromo")

print("Longitud de la cadena limpia:", len(cadena_limpia))