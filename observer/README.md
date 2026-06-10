# Observer Method

## Categoria: Padrão Comportamental

## Contexto 

Em um sistema de propriedade rural inteligente qual possui um sensor de umidade, quando o nível chega a um estádo crítico diferentes sistemas precisam ser avisados automaticamente. Esses sistemas no caso apresentado seriam o sistema de irrigação o aplicativo do produtor rural e o agrônomo responsável.

## Problema

Sem o padrão do observer, o sensor precisaria conhecer diretamente todos os sistemas que precisam ser notificados, dessa forma toda vez que um novo sistema fosse adicionado e precisasse ser notificado, seria necessário modificar o código do sensor, aumentando o acoplamento e dificultando a manutenção.

## Solução 

O padrão Observer permite que diversos objetos sejam notificados quando ocorre uma mudança de estado em outro objeto.

No caso apresentado, o o sensor de umidade atua como objeto observado(Subject), enquanto o agrônomo, sistema de irrigação e o aplicativo do produtor atuam como observadores(Observers).
 Quando a umidade atinge um valor crítico, o sensor notifica todos os observadores cadastrados sem precisar conhecer detalhes sobre implementações.



## Implementação

Foi criada uma classe abstrata chamada `Observador`, responsável por definir o método obrigatório que é `atualizar()`

As classes `Agronomo` `SistemaIrrigacao` e `AplicativoProdutor` implementaram esse método para reagir ao alerta de umidade crítica.

A clase `SensorUmidade` representa o objeto observado. Ela mantem uma lista de observadores cadastrados e possui método para adicionar, remover e notificar observadores.

Quando uma leitura de umidade abaixo do valor crítico é detectada, o sensor executa a notificação de todos os registrados.

## Benefícios

Redução do acoplamento entre o sensor e os sistemas de notificação;
Facilidade para adicionar novos observadores;
Melhor organização da comunicação entre objetos;
Maior flexibilidade para a expansão do sistema.

## Explicação do código implementado
 Serve apenas para fins de entendimento do padrão observer uma aplicação real seria muito mais complexa envolveria mútliplos sensores, banco de dados, comunicação em rede e outros padrões de projeto.

### Estrutura geral

A implementação foi dividida em dois arquivos: 

`observer.py` Contem as classes relacionadas ao padrão Observer.
`cliente.py` Simula o sistema de monitoramento.

#### Classe Abstrata Observador

A Classe `Observador` representa o contrato que todos os observadores devem seguir. Ela define o método obrigatório: `atualizar(umidade)` Esse método será executaddo semrpe que o sensor detectar uma condição crítica de umidade.

#### Observadores concretos
As classes: `Agronomo` `SistemaIrrigacao` `AplicativoProdutor` são os observadores concretos cada um implementa o método `atualizar()` de forma diferente realizando ações específicas quando o alerta é recebido.


#### Classe SensorUmidade 

A classe `SensorUmidade`representa o objeto observado (Subject).

Ela mantém uma lista de observadores cadastrados através do atributo:`observadores` Além disso, implementa os métodos: `adicionar_observador()` `remover_observador()` `notificar_observadorees()` que permitem gerenciar e notificar todos os observadores registrados.

#### Coleta de Dados: 

O método coletar_dados() simula leiturasa de umidade utilizando valores aleatórios.

Quando a umidade fica abaixo do valor crítico definido, o sensor executa o método: `notificar_observadores()` que percorre a lista de observadores e envia o alerta para cada um deles.

## Código Cliente

O arquivo `cliente.py` representa o sistema de monitoramento. Neles são criados os observadores e realizado o cadastro junto ao sensor de umidade, após isso o sensor realiza leituras periódicas e, quando uma condifção crítica é dectada, todos os observadores cadastrados recebem automaticament a notificação.

## Referência

Refactoring Guru. Factory Method.
https://refactoring.guru/pt-br/design-patterns/observer
