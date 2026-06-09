# Factory Method

## Categoria: Padrão Criacional

## Contexto 

Em um sistema de propriedade rural inteligente, que utiliza de sensores para verificar diversos parâmetros como: sensores de umidade, PH temperatura, etc. O sistema precisa criar diferentes tipos de sensores sem depender diretamente das classes concretas.

## Problema

Sem o padrão Factory Method, o sistema precisaria diretamente instanciar cada tipo de sensor novo adicionado. Isso aumentaria o acoplamento entre o código cliente e as implementações concretas dos sensores. Com isso toda vez que um novo sensor fosse instalado teria que ser modificado partes do código já existente no sistema.

## Solução 

O padão Factory Method delega a criação dos objetos para classes criadoras. Dessa forma o código cliente trabalha apenas com abstrações e não precisa conhecer a implementação concreta das classes dos sensores. O que facilita a manutenção e expansão do sistema.

## Implementação

Foi criada uma hierarquia de sensores representada pela classe abstrata Sensor e suas implementações concretas, a criação dos sensores é realizada pela classe criadora que implementa o método factory responsável por retornar o sensor apropriado.

## Benefícios

Redução do Acoplamento.
Facilidade de adicionar novos sensores(principal ponto forte).
Melhor organização do código.

## Explicação do código implementado
 Serve apenas para fins de entendimento do padrão Factroy Method uma aplicação real seria muito mais complexa e envolveria muitos outros padrões.

### Estrutura geral

A implementação foi dividida em dois arquivos: 

`factory.py` Contem as classes relacionadas ao padrão Factory Method.
`cliente.py` Simula o sistema de monitoramento por sensores.

#### Classe abstrata sensor

A Classe `Sensor` representa o produto abstrato do padrão. Ela define os methodos obrigatórios que todos os sensores devem implementar: `coletar_dados()` `exibir_dados()` Dessa forma qualquer sensor criado terá essas duas funçoes base.

#### Sensores concretos
As classes `SensorUmidade` `SensorTemperatura` `SensorPH` são os produtos concretos.

Cada uma implementa os métodos definidos pela classe abstrata `Sensor` que simulam sensores usados em diferentes funções na fazenda: Umidade do solo, Temperatura do Ambiente  e PH do solo.

#### Classe Abstrata CriadorSensor 

A classe `CriadorSensor` representa o criador abstrato padrão. Ela define o método `criar_sensor()` que cria os objetos. Com isso o código cliente não precisa saber qual sensor será criado, apenas que receberá um objeto do tipo Sensor.

#### Criadores Concretos: 

As classes: `CriadorSensorUmidade` `CriadorSensorTemperatura` `CriadorSensorPH` são os criadores concretos, cada  um sobrescreve o método `criar_sensor()` para retornar um tipo específico de sensor.

## Código Cliente

O arquivo `cliente.py` representa o sistema de monitoramento. O cliente solicita um sensor através do criador e utiliza seus métodos sem conhecer a implementação concreta. 


## Referência

Refactoring Guru. Factory Method.
https://refactoring.guru/pt-br/design-patterns/factory-method