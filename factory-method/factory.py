from abc import ABC, abstractmethod
import random


# Produto Abstrato

class Sensor(ABC):

    @abstractmethod
    def coletar_dados(self):
        pass

    @abstractmethod
    def exibir_dados(self):
        pass


#Produtos Concretos

class SensorUmidade(Sensor):

    def __init__(self):
        self.umidade = None

    def coletar_dados(self):
        self.umidade = random.randint(20,90)

    def exibir_dados(self):
        return f"Umidade do solo: {self.umidade}%"


class SensorTemperatura(Sensor):

    def __init__(self):
        self.temperatura = None

    def coletar_dados(self):
        self.temperatura = random.randint(15,40)

    def exibir_dados(self):
        return f"Temperatura da estufa: {self.temperatura}°C"


class SensorPH(Sensor):

    def __init__(self):
        self.ph = None

    def coletar_dados(self):
        self.ph = round(random.uniform(4.5,8.0),1)

    def exibir_dados(self):
        return f"pH do solo: {self.ph}"


#Criador Abstrato

class CriadorSensor(ABC):

    @abstractmethod
    def criar_sensor(self):
        pass


#Criadores Concrtetos
class CriadorSensorUmidade(CriadorSensor):

    def criar_sensor(self):
        return SensorUmidade()


class CriadorSensorTemperatura(CriadorSensor):

    def criar_sensor(self):
        return SensorTemperatura()


class CriadorSensorPH(CriadorSensor):

    def criar_sensor(self):
        return SensorPH()
