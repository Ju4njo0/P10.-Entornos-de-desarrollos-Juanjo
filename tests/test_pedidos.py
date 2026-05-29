from pedidos import calcular_descuento


def test_calcular_descuento_mayor_100():
    # Si el importe es 150, el descuento (10%) debe ser 15
    assert calcular_descuento(150) == 15.0

def test_calcular_descuento_mayor_50():
    # Si el importe es 70, el descuento (5%) debe ser 3.5
    assert calcular_descuento(70) == 3.5

def test_calcular_descuento_menor_50():
    # Si el importe es 30, el descuento debe ser 0
    assert calcular_descuento(30) == 0
