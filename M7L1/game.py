from speech import transcribir
import random
from p1 import tracductor
#Crear un diccionario con 3 nieveles de palabras en ingles

dictionary_e =  {
    "facil" : ["hello", "Cat", "Sun"],
    "intermedio" : ["Challenge ", "Improve","Achieve"],
    "dificil": ["Quintessential", "Mellifluous"]
}
dictionary_es =  {
    "facil" : ["Hola","Gato","Sol"
"Lo más puro","Melifluoa"],
    "intermedio" : ["Desafío","Mejorar","Lograr"],
    "dificil": ["Lo más puro","Melifluoa"]
}
dictionary_fr =  {
    "facil" : ["Bonjour", "Chat", "Soleil"],
    "intermedio" : ["Défi", "Améliorer","Accomplir"],
    "dificil": ["Quintessence","Melliflu"]
}	
def play(nivel, idioma):
    if idioma == "en-EN":
        palabras = dictionary_e.get(nivel, [])
    if idioma == "es-ES":
        palabras = dictionary_es.get(nivel, [])
    #for palabra in dictionary_e[nivel]:
        #palabras.append(palabra)
    if not palabras:
        print ("La dificultad seleccionada es erronea")
        return 
    #if nivel not in dictionary_e.keys():
        #print ("La dificultad seleccionada es erronea")
        #return
    puntos = 0
    for i in range(3):
        palabra_azar = random.choice(palabras)
        print("Por favor, pronuncie esta palabra: ", palabra_azar)
        palabra_grab = transcribir(idioma)
        #while palabra_grab == "Error":
            #palabra_grab = transcribir()
        if palabra_grab == palabra_azar:
            print("Correcto! ")
            puntos += 1
        else:
            print("Fallaste :c"," pero pronunciaste",tracductor(palabra_grab, ) )
    print("El juego termino")

idioma = input("seleccione un idioma: ")
idiomatra = input("seleccione un idioma de traducción: ")
while idioma != "Ingles" and idioma != "Español":
    print("Idioma erroneo")
    idioma = input("seleccione un idioma: ")
    print(idioma)
while idiomatra != "Ingles" and idioma != "Español":
    print("Idioma erroneo")
    idiomatra = input("seleccione un idioma: ")
    print(idioma)
if idioma == "Ingles":
    idioma = "en-EN"
elif idioma == "Español":
    idioma = "es-ES"
if idiomatra == "Ingles":
    idiomatra = "en-EN"
elif idiomatra == "Español":
    idiomatra = "es-ES"
nivel = input("Seleccione un niverl: [facil]-[intermedio]-[dificil]")
play(nivel.lower(), idioma)

        
        

