from decimal import Decimal, ROUND_HALF_UP


def calcular_total(valor):
    """Retorna o preço final em reais, com arredondamento comercial."""
    preco = Decimal(str(valor))
    if preco < 0:
        raise ValueError("O valor da compra deve ser maior ou igual a zero.")
    if preco >= 500:
        fator = Decimal("0.80")
    elif preco >= 100:
        fator = Decimal("0.90")
    else:
        fator = Decimal("1")
    return (preco * fator).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
