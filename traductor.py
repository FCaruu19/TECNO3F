from deep_translator import GoogleTranslator

while True:
    texto = input("Escribe en inglés (o 'salir' para terminar): ")
    if texto.lower() == "salir":
        break
    traduccion = GoogleTranslator(source="en", target="es").translate(texto)
    print("👉 Traducción:", traduccion, "\n")

