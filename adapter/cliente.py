from adapter import(
    SensorUmidadeAntigo,
    AdaptadorSensorUmidade
)

sensor_antigo = SensorUmidadeAntigo()

sensor = AdaptadorSensorUmidade(sensor_antigo)

print("Sistema de monitoramento Agrícola")
print(sensor.ler_dados())