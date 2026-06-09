from factory import (
    CriadorSensorUmidade,
    CriadorSensorTemperatura,
    CriadorSensorPH
)


def monitorar_setor(nome_setor, criador):

    sensor = criador.criar_sensor()

    sensor.coletar_dados()

    print(f"\n=== {nome_setor} ===")
    print(sensor.exibir_dados())


monitorar_setor(
    "Sistema de Irrigação",
    CriadorSensorUmidade()
)

monitorar_setor(
    "Estufa",
    CriadorSensorTemperatura()
)

monitorar_setor(
    "Controle de Fertilidade",
    CriadorSensorPH()
)