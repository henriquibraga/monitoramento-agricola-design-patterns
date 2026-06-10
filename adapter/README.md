# Adapter Method
## Categoria: Padrão Estrutural

## Contexto
Em uma propriedade rural, inteligente, um novo sistema de monitoramento agrícola foi implantado. Entretanto a fazenda já possuía sensores antigos instalados que utilizavam uma interface diferente a esperada pelo novo sistema.

## Problema 
O sistema de monitoramento espera trabalhar com os sensores que possuam o método `ler_dados()`, porém o sensor antigo apenas disponibiliza o método  `obter_leitura()`. Como as interfaces não são compatíveis, o sistema não consegue utilizar diretamente o sensor legado.

## Solução

O padrão Adapter permite que classes com interfaces incompatíveis trabalhem juntas sem que seja necessário modificar suas implementações. Nesse exemplo foi criado um adaptador para converter as chamadas do método `ler_dados` para o método `obter_leitura` do sensor antigo. Assim o sistema moderno consegue utilizr o sensor legado de forma transparente.

## Implementação

A classe `SensorUmidadeAntigo` representa o sensor legado da fazenda.

A classe `AdaptadorSensorUmidade` atua como adaptador, recebendo uma instância do sensor antigo e convertendo sua interface para o formato esperado pelo sistema de monitoramento.

## Benefícios

Reutilização de sistemas legados; Reduz a necessidade de alteração do código já existente; Melhor compatibilidade entre componentes desenvolvidos em momentos diferentes; Facilidade de integração entre sistemas.

## Explicação do código implementado

Serve apenas para fins de entendimento do padrão Adapter. Em uma aplicação real, diversos sensores e sistemas externos poderiam ser integrados através de adaptadores semelhantes.

## Estrutura Geral

A implementação foi dividida em dois arquivos:
`adapter.py` contém as classes relacionadas ao padrão Adapter, `cliente.py` simula o sistema de monitoramento agrícola.

## Sensor Antigo

A classe  `SensorUmidadeAntigo ` representa um sensor legado já existente na propriedade que disponibiliza apenas o método: `obter_leitura()` que retorna os dados coletados pelo sensor.

## Adaptador

A classe `AdaptadorSensorUmidade` representa o Adapter, ela recebe uma instância do sensor antigo e disponibiliza o método: `ler_dados()` que é a interface esperada pelo sistema moderno. Internamente, o adaptador converte a chamada  para: `obter_leitura()` mantendo a compatibilidade entre os dois componentes.

## Código Cliente

O arquivo `cliente.py` representa o sistema de monitoramento agrícola. O cliente utiliza apenas o método `ler_dados()`, sem precisar conhecer a implementação ou a interface original do sensor antigo.

Referência

Refactoring Guru. Adapter.

https://refactoring.guru/pt-br/design-patterns/adapter