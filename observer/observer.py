import random
from abc import ABC, abstractmethod


# Observador Abstratro

class Observador(ABC):

    @abstractmethod
    def atualizar(self, umidade):
        pass

# Observers concretos 

class Agronomo(Observador):

    def atualizar(self, umidade):
        print(f"[Agronomo] Umidade critica detectada:{umidade}%")

class SistemaIrrigação(Observador):
    def atualizar(self, umidade):
        print(f"[Irrigação] Sistema acionado. Unidade atual:{umidade}%")

class AplicativoProdutor(Observador):
    def atualizar(self, umidade):
        print(f"[Aplicativo] Alerta enviado ao produtor. Umidade:{umidade}%")

# Subject

class SensorUmidade:

    def __init__(self):
        self.observadores = []
        self.umidade = 0
    
    def adicionar_observador(self, observador):
        self.observadores.append(observador)
    
    def remover_observador(self,  observador):
        self.observadores.remove(observador)
    
    def notificar_observadores(self):

        for observador in self.observadores:
            observador.atualizar(self.umidade)
    
    def coletar_dados(self):

        self.umidade = random.randint(10, 90)

        print(f"\n Umidade atual: {self.umidade}%")

        if self.umidade < 30:
            print("ALERTA: Umidade Crítica!")
            self.notificar_observadores()
    

