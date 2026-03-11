from fastapi import FastAPI
from pydantic import BaseModel
import json
app = FastAPI(
	title="API de Programación Agéntica - EPII Diurno",
        description="Elaborado por Camilo Lugo",
        version="1.0.0.",
        contact={
                "name": "Camilo Lugo",
                "email": "calugot8@ul.edu.co",
		}
)
@app.get("/")
def initialEndpoint():
	return{"message":"Hola Mundo"}

@app.get("/exercise1")
def exercise1():
	nombre = "Camilo"
	return{"exercise":1, "value": nombre}

@app.get("/exercise2")
def exercise2():
	n1 = 10
	n2 = 15
	suma = n1 + n2
	return{"exercise":2, "num1 =": n1, "num2 =": n2, "total suma:": suma}

@app.get("/exercise3")
def exercise3():
	num = 10
	if num % 2 == 0:
		resultado = "par"
	else:
		resultado = "impar"
	return{"exercise":3, "numero: ": num, "es par o impar:": resultado}

@app.get("/exercise4")
def exercise4():
        lista = [1, 2, 3, 4, 5]
        recorrido = []
        for elemento in lista:
                recorrido.append(elemento)
        return{"exercise":4, "lista:": lista, "recorrido:": recorrido}

@app.get("/exercise5")
def exercise5():
        def multiplicar(a, b):
                return a * b
        n1 = 6
        n2 = 7
        resultado = multiplicar(n1, n2)
        return{"exercise":5, "num1 =": n1, "num2 =": n2, "resultado:": resultado}

@app.get("/exercise6")
def exercise6():
        persona = {
                "nombre": "Camilo",
                "edad": 20,
                "rol": "Estudiante"
        }
        return{"exercise":6, "persona:": persona}

@app.get("/exercise7")
def exercise7():
        persona = {
                "nombre": "Camilo",
                "edad": 20,
                "ciudad": "Barranquilla"
        }
        claves = list(persona.keys())
        return{"exercise":7, "claves:": claves}

@app.get("/exercise8")
def exercise8():
        class Producto:
                def __init__(self, nombre, precio):
                        self.nombre = nombre
                        self.precio = precio
        p = Producto("Laptop", 1500)
        return{"exercise":8, "nombre:": p.nombre, "precio:": p.precio}

@app.get("/exercise9")
def exercise9():
        try:
                resultado = 10 / 0
        except ZeroDivisionError as e:
                resultado = str(e)
        return{"exercise":9, "resultado:": resultado}

@app.get("/exercise10")
def exercise10():
        lista = list(range(1, 11))
        return{"exercise":10, "lista 1-10:": lista}

@app.get("/exercise11")
def exercise11():
        lista = [1, 2, 3, 4, 5]
        duplicada = [x * 2 for x in lista]
        return{"exercise":11, "lista original:": lista, "lista duplicada:": duplicada}

@app.get("/exercise12")
def exercise12():
        def mayor(a, b):
                if a > b:
                        return a
                else:
                        return b
        n1 = 18
        n2 = 25
        resultado = mayor(n1, n2)
        return{"exercise":12, "num1 =": n1, "num2 =": n2, "mayor:": resultado}

@app.get("/exercise13")
def exercise13():
        try:
                with open("archivo.txt", "r") as f:
                        contenido = f.read()
        except FileNotFoundError as e:
                contenido = str(e)
        return{"exercise":13, "contenido:": contenido}

@app.get("/exercise14")
def exercise14():
        persona = {
                "nombre": "Camilo",
                "edad": 20,
                "ciudad": "Barranquilla"
        }
        persona_json = json.dumps(persona)
        return{"exercise":14, "dict a json:": persona_json}












	
