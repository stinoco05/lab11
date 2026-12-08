class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False

    def retirar(self, monto):
        if 0 < monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def consultar_saldo(self):
        return self.saldo



cuenta = CuentaBancaria("Carlos", 500)

res_deposito = cuenta.depositar(100)
print(f"Depósito de 100 exitoso: {res_deposito} | Saldo: {cuenta.consultar_saldo()}")

res_retiro_valido = cuenta.retirar(200)
print(f"Retiro de 200 exitoso: {res_retiro_valido} | Saldo: {cuenta.consultar_saldo()}")

res_retiro_invalido = cuenta.retirar(600)
if not res_retiro_invalido:
    print("Error: Fondos insuficientes o monto inválido para retirar 600.")
print(f"Retiro de 600 exitoso: {res_retiro_invalido} | Saldo final: {cuenta.consultar_saldo()}")