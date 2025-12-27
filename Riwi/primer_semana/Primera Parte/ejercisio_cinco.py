# 5. Convertir Celsius a Fahrenheit
# Crea una función celsius_a_fahrenheit(c).

def celsius_a_fahrenheit():
    grados_celcius = float(input("Ingresa los grados celcius"))
    fahrenheit = (grados_celcius * 1.8) + 32
    print(f"los grados que diste {grados_celcius} equivalen a estos grados en fahrenheit {fahrenheit}")
    
celsius_a_fahrenheit()

# def celsius_a_fahrenheit(grados):
#     fahrenheit = (grados * 1.8) + 32
#     print(f"los grados que diste {grados} equivalen a estos grados en fahrenheit {fahrenheit}")
    
# celsius_a_fahrenheit(12)