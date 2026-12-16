
from ams.baseline import EstadoDaFrota, decidir


def main() -> None:
    leitura = {
        "udi": 4384,
        "tipo": "L",
        "temperatura_ar": 301.7,
        "temperatura_processo": 309.5,
        "rotacao": 1298,
        "torque": 65.5,
        "desgaste": 229,
        "falhou_depois": 0,
    }
    print(f"resultado: decisão da linha de base = {decidir(leitura, EstadoDaFrota())}")


if __name__ == "__main__":
    main()
