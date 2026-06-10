from observer import (
    SensorUmidade, Agronomo, SistemaIrrigação, AplicativoProdutor
)

sensor = SensorUmidade()

sensor.adicionar_observador(Agronomo())
sensor.adicionar_observador(SistemaIrrigação())
sensor.adicionar_observador(AplicativoProdutor())

for _ in range (5):
    sensor.coletar_dados()