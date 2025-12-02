"""
Módulo de operación de resta
"""

def restar(a: float, b: float) -> float:
    """
    Resta dos números: a - b.
    
    Args:
        a (float): Minuendo
        b (float): Sustraendo
        
    Returns:
        float: Resultado de la resta
        
    Examples:
        >>> restar(5, 3)
        2.0
        >>> restar(10, 15)
        -5.0
    """
    try:
        resultado = float(a) - float(b)
        return resultado
    except (ValueError, TypeError) as e:
        raise ValueError(f"Error en resta: {e}")

# Función adicional para restar secuencialmente
def restar_secuencial(numeros: list) -> float:
    """
    Resta secuencialmente los números de una lista.
    Ejemplo: [10, 2, 3] = 10 - 2 - 3 = 5
    
    Args:
        numeros (list): Lista de números
        
    Returns:
        float: Resultado de la resta secuencial
    """
    if not numeros:
        return 0.0
    
    try:
        resultado = float(numeros[0])
        for num in numeros[1:]:
            resultado -= float(num)
        return resultado
    except (ValueError, TypeError) as e:
        raise ValueError(f"Valor no numérico en la lista: {e}")

if __name__ == "__main__":
    # Pruebas básicas del módulo
    print("Pruebas del módulo resta:")
    print(f"10 - 4 = {restar(10, 4)}")
    print(f"5 - 8 = {restar(5, 8)}")
    print(f"Resta secuencial [20,5,3,2] = {restar_secuencial([20,5,3,2])}")