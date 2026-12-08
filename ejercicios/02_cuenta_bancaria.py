
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo



cuenta_1 = CuentaBancaria("Elena", 1000)
cuenta_2 = CuentaBancaria("Marco", 2500)


print(f"Cuenta 1 -> Titular: {cuenta_1.titular}, Saldo: {cuenta_1.saldo}")
print(f"Cuenta 2 -> Titular: {cuenta_2.titular}, Saldo: {cuenta_2.saldo}")


cuenta_1.saldo = 1500


print("\nDespués de modificar cuenta_1:")
print(f"Saldo cuenta 1: {cuenta_1.saldo}")
print(f"Saldo cuenta 2: {cuenta_2.saldo}")