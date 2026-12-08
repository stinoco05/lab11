def depositar(cuenta, monto):
    """Agrega el monto al saldo de la cuenta si es mayor que cero."""
    if monto > 0:
        cuenta["saldo"] += monto
        return True
    return False



cuenta_1 = {"titular": "Ana", "saldo": 1000}
cuenta_2 = {"titular": "Luis", "saldo": 2000}


exito_1 = depositar(cuenta_1, 500)
print(f"Depósito en cuenta de {cuenta_1['titular']} exitoso: {exito_1}")


exito_2 = depositar(cuenta_2, -100)
print(f"Depósito en cuenta de {cuenta_2['titular']} exitoso: {exito_2}")


print(f"Saldo final {cuenta_1['titular']}: {cuenta_1['saldo']}")
print(f"Saldo final {cuenta_2['titular']}: {cuenta_2['saldo']}")