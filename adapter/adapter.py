import random 

#Sensor Antigo

class SensorUmidadeAntigo:

    def obter_leitura(self):
        return f"Umidade do Solo: {random.randint(20, 90)}%" 
    
# Adapter

class AdaptadorSensorUmidade:

    def __init__ (self, sensor_antigo):
        self.sensor_antigo = sensor_antigo

    def ler_dados(self):
        return self.sensor_antigo.obter_leitura()