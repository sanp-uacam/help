"""
Módulo de operación de suma
"""

def sumar(a: float, b: float) -> float:
    """
    Suma dos números.
    
    Args:
        a (float): Primer número
        b (float): Segundo número
        
    Returns:
        float: Resultado de la suma
        
    Examples:
        >>> sumar(5, 3)
        8.0
        >>> sumar(2.5, 1.5)
        4.0
    """
    try:
        resultado = float(a) + float(b)
        return resultado
    except (ValueError, TypeError) as e:
        raise ValueError(f"Error en suma: {e}")

# Función adicional para sumar múltiples números
def sumar_lista(numeros: list) -> float:
    """
    Suma todos los números en una lista.
    
    Args:
        numeros (list): Lista de números a sumar
        
    Returns:
        float: Suma total
    """
    if not numeros:
        return 0.0
    
    total = 0.0
    for num in numeros:
        try:
            total += float(num)
        except (ValueError, TypeError):
            raise ValueError(f"Valor no numérico en la lista: {num}")
    
    return total

if __name__ == "__main__":
    # Pruebas básicas del módulo
    print("Pruebas del módulo suma:")
    print(f"5 + 3 = {sumar(5, 3)}")
    print(f"2.5 + 1.5 = {sumar(2.5, 1.5)}")
    print(f"Suma de lista [1,2,3,4] = {sumar_lista([1,2,3,4])}")