# UNIVERSIDADE DO VALE DO ITAJAI

## ESCOLA DO MAR, CIENCIA E TECNOLOGIA

## CURSO DE BACHARELADO EM CIENCIA DA COMPUTACAO

## PROJETO DE SISTEMAS EMBARCADOS

# SISTEMA EMBARCADO DE MONITORAMENTO DE UMIDADE DO SOLO COM ESP32 E INTERFACE WEB INDEPENDENTE

por

<Nome do Autor 1>

<Nome do Autor 2>

<Nome do Autor 3>

Itajai (SC), junho de 2026

---

# UNIVERSIDADE DO VALE DO ITAJAI

## ESCOLA DO MAR, CIENCIA E TECNOLOGIA

## CURSO DE BACHARELADO EM CIENCIA DA COMPUTACAO

## PROJETO DE SISTEMAS EMBARCADOS

# SISTEMA EMBARCADO DE MONITORAMENTO DE UMIDADE DO SOLO COM ESP32 E INTERFACE WEB INDEPENDENTE

por

<Nome do Autor 1>

<Nome do Autor 2>

<Nome do Autor 3>

Relatorio apresentado como requisito parcial da disciplina Projeto de Sistemas Embarcados do Curso de Bacharelado em Ciencia da Computacao para analise e aprovacao.

Professor Responsavel: Paulo Roberto Valim

Itajai (SC), junho de 2026

---

# SUMARIO

1 INTRODUCAO

1.1 Definicao do problema

1.2 Solucoes existentes

1.3 Solucao proposta

1.4 Mercado

1.5 Analise de viabilidade

2 PROJETO

2.1 Visao geral

2.2 Premissas

2.3 Analise de requisitos

2.4 Arquitetura de hardware

2.5 Arquitetura de software

2.6 Lista de materiais

3 DESENVOLVIMENTO

3.1 Implementacao

3.2 Verificacao

3.3 Resultados

4 CONSIDERACOES FINAIS / CONCLUSOES

REFERENCIAS

---

# 1 INTRODUCAO

## 1.1 DEFINICAO DO PROBLEMA

A manutencao adequada da umidade do solo e uma atividade simples em aparencia, mas sujeita a erros frequentes em ambientes domesticos, hortas escolares, pequenos viveiros e cultivos de baixo porte. A decisao de regar uma planta costuma ser tomada por observacao visual, toque superficial do substrato ou por rotinas fixas, como "regar todos os dias". Esses metodos podem causar dois problemas opostos: falta de agua, que prejudica o desenvolvimento da planta, ou excesso de irrigacao, que favorece apodrecimento de raizes, desperdicio de agua e maior ocorrencia de fungos.

O problema ganha relevancia quando se considera que a agricultura e atividades relacionadas ao cultivo sao grandes usuarias de agua. A FAO informa que a agricultura responde, em media, por aproximadamente 70% das retiradas globais de agua doce, e destaca que praticas de irrigacao mais eficientes sao essenciais para reduzir pressao sobre recursos hidricos (FAO, 2017). Embora o presente prototipo seja voltado a uma escala domestica e educacional, o principio de monitorar a umidade antes de irrigar esta alinhado a praticas de manejo racional da agua.

Em pequenos cultivos, o usuario normalmente nao possui instrumentos para medir a condicao hidrica do solo. Sensores profissionais, controladores de irrigacao e plataformas de automacao comercial existem, mas podem ter custo elevado, dependem de aplicativos proprietarios, exigem contas em nuvem ou nao sao adequados para uso didatico. Tambem ha solucoes simples, como medidores analogicos de solo e o sistema Irrigas da Embrapa, que demonstram a utilidade de indicar a necessidade de irrigacao, mas nem sempre oferecem uma interface digital acessivel por rede local ou pela web (EMBRAPA, 2026).

Assim, a dor identificada e a dificuldade de obter uma indicacao objetiva, barata e independente de plataformas fechadas sobre a necessidade de rega. O publico-alvo inicial inclui estudantes de sistemas embarcados, pessoas que cultivam plantas em apartamentos e casas, pequenos produtores de mudas, hortas comunitarias e laboratorios didaticos que desejam demonstrar aquisicao de dados, comunicacao sem fio e interface web.

## 1.2 SOLUCOES EXISTENTES

Foram identificadas solucoes comerciais e tecnicas que resolvem parte do problema:

- Medidores analogicos de umidade do solo: produtos simples, normalmente sem alimentacao externa, com haste inserida no solo e escala visual. Sao baratos, mas exigem leitura local e manual.
- Sensores de umidade com modulos resistivos: comuns em kits Arduino, possuem baixo custo, mas os eletrodos metalicos entram em contato direto com o solo e tendem a oxidar com o tempo, reduzindo confiabilidade.
- Sensores capacitivos de umidade: medem variacao capacitiva associada a umidade do substrato, com trilhas protegidas por mascara e menor exposicao a corrosao. Requerem calibracao, mas sao mais adequados para uso prolongado.
- Solucoes comerciais de monitoramento de plantas: incluem sensores com Bluetooth ou Wi-Fi e aplicativos moveis. Geralmente oferecem boa experiencia ao usuario, mas podem depender de aplicativo proprietario, cadastro em nuvem e maior custo.
- Controladores de irrigacao inteligentes: produtos voltados a jardins e sistemas de irrigacao, com agendamento e automacao. O custo e a complexidade podem ser excessivos para uma planta individual ou uso didatico.
- Irrigas da Embrapa: sistema de controle de irrigacao baseado em capsula porosa que indica a tensao de agua no solo. E duravel, de custo relativamente baixo e aplicavel a hortas e vasos, mas sua leitura e essencialmente local e nao integra, por si so, uma interface web (EMBRAPA, 2026).

Quadro 1 - Comparativo da solucao proposta com solucoes existentes

| Solucao | Conectividade | Custo estimado | Dependencia de plataforma | Observacao |
| --- | --- | --- | --- | --- |
| Medidor analogico de solo | Nao possui | Baixo | Nenhuma | Requer leitura manual e local |
| Sensor resistivo com Arduino | Opcional | Muito baixo | Nenhuma | Suscetivel a corrosao no solo |
| Sensor capacitivo isolado | Opcional | Baixo | Nenhuma | Requer circuito/controlador externo |
| Sensor comercial para plantas | Bluetooth ou Wi-Fi | Medio a alto | Aplicativo proprietario | Boa usabilidade, menor autonomia de software |
| Controlador inteligente de irrigacao | Wi-Fi | Alto | App/nuvem do fabricante | Focado em irrigacao automatizada |
| Irrigas (Embrapa) | Nao possui por padrao | Baixo | Nenhuma | Leitura simples, sem interface web nativa |
| Solucao proposta | Wi-Fi com pagina web | Baixo | Software proprio e aberto | Foco em baixo custo, didatica e independencia |

## 1.3 SOLUCAO PROPOSTA

A solucao proposta e um prototipo de sistema embarcado que monitora periodicamente a umidade do solo de uma planta e disponibiliza o estado de hidratacao em uma pagina web simples. O sistema utiliza um microcontrolador ESP32, escolhido por integrar Wi-Fi, possuir conversores analogico-digitais e ser amplamente utilizado em ambientes educacionais de baixo custo (ESPRESSIF SYSTEMS, 2025). O sensor utilizado e do tipo capacitivo, por apresentar maior resistencia a corrosao do que sensores resistivos de hastes expostas.

O funcionamento geral e o seguinte:

1. O sensor capacitivo e inserido no solo proximo a regiao das raizes.
2. O ESP32 realiza leituras analogicas periodicas do sensor.
3. O firmware calcula uma media de amostras para reduzir ruido.
4. O valor bruto e convertido para uma porcentagem aproximada de umidade, conforme parametros de calibracao para solo seco e solo umido.
5. O ESP32 transmite os dados via Wi-Fi para um servidor web simplificado usando HTTP.
6. O servidor armazena a ultima leitura recebida e disponibiliza uma pagina online.
7. O usuario acessa a pagina pelo navegador e visualiza se a planta precisa ou nao de rega.

O diferencial do projeto esta na combinacao de baixo custo, uso de componentes acessiveis e autonomia de software. Em vez de depender de aplicativo comercial, conta de usuario ou servico de nuvem fechado, a solucao usa tecnologias abertas e compreensiveis no contexto da disciplina: C/C++ na parte embarcada, Wi-Fi, HTTP e uma interface web hospedada em servidor simples.

## 1.4 MERCADO

O mercado potencial do prototipo pode ser analisado em dois niveis. O primeiro e domestico e educacional, formado por pessoas que cultivam plantas ornamentais, hortas em vasos, jardins pequenos e estudantes que precisam aprender conceitos de instrumentacao, microcontroladores e comunicacao sem fio. O segundo e de pequenos produtores de mudas, viveiros e hortas urbanas que podem se beneficiar de uma ferramenta simples de apoio a decisao de irrigacao.

Dados do CEPEA e do IBRAFLOR indicam que a cadeia brasileira de flores e plantas ornamentais gerou PIB de R$ 21,23 bilhoes em 2024 e aproximadamente 265 mil empregos diretos. O setor envolve milhares de produtores, area cultivada superior a 16 mil hectares e grande numero de pontos de venda no varejo (CEPEA; IBRAFLOR, 2024). Esses dados mostram que existe um ecossistema economico relevante ligado ao cultivo, venda e manutencao de plantas, no qual solucoes simples de monitoramento podem ter aplicacao.

Como modelo de receita para um produto derivado do prototipo, poderiam ser considerados:

- Venda direta de kit educacional com ESP32, sensor, cabos e manual.
- Venda de modulo montado para uso em vasos e pequenas hortas.
- Prestacao de servico de instalacao e calibracao para pequenos viveiros.
- Distribuicao do software como codigo aberto, com receita associada a hardware, suporte ou treinamento.

Por se tratar de um prototipo academico, a prioridade nao e maximizar receita, mas demonstrar viabilidade tecnica, clareza de requisitos e potencial de evolucao para um produto de baixo custo.

## 1.5 ANALISE DE VIABILIDADE

A solucao e viavel como prova de conceito porque utiliza componentes disponiveis comercialmente e ferramentas acessiveis. O ESP32 pode ser programado pela Arduino IDE, atende ao requisito de uso de C/C++ na parte embarcada e possui conectividade Wi-Fi integrada. O sensor capacitivo de umidade e simples de conectar, pois fornece uma saida analogica compativel com leitura por ADC. O servidor web pode ser implementado em Python usando apenas bibliotecas padrao, dispensando instalacao de frameworks.

A complexidade do projeto e adequada a disciplina porque envolve:

- leitura analogica de sensor;
- filtragem simples por media de amostras;
- calibracao basica;
- decisao por limiar;
- comunicacao sem fio via Wi-Fi;
- protocolo HTTP;
- desenvolvimento de interface web;
- plano de verificacao com requisitos funcionais e nao funcionais.

Os principais riscos tecnicos sao a variacao de leitura do sensor conforme tipo de solo, a necessidade de calibracao em condicoes reais, a estabilidade da rede Wi-Fi e a protecao fisica do circuito contra umidade. Esses riscos podem ser controlados com calibracao inicial, caixa plastica para o ESP32, uso de cabos adequados e testes em diferentes niveis de umidade.

---

# 2 PROJETO

## 2.1 VISAO GERAL

A Figura 1 apresenta uma visao simplificada da aplicacao proposta.

Figura 1 - Visao geral do sistema

```text
        Solo / vaso
            |
            v
+-----------------------+       Wi-Fi / HTTP        +-----------------------+
| Sensor capacitivo de  | -------------------------> | Servidor web simples |
| umidade do solo       |                            | Python / rede local  |
+-----------------------+                            +-----------------------+
            |                                                   |
            v                                                   v
+-----------------------+                            +-----------------------+
| ESP32                 |                            | Pagina web no        |
| leitura ADC + Wi-Fi   |                            | navegador do usuario |
+-----------------------+                            +-----------------------+
```

O sensor mede uma grandeza eletrica associada a umidade do solo. O ESP32 le esse sinal analogico e converte a leitura em uma estimativa percentual. A cada intervalo definido, o firmware envia uma mensagem em formato JSON ao servidor. O servidor recebe a leitura, salva o ultimo estado e apresenta ao usuario uma pagina com a porcentagem estimada, valor bruto do ADC, horario da ultima atualizacao e indicacao textual: "necessita rega" ou "umidade adequada".

A interface foi projetada para ser acessada por navegador, sem instalacao de aplicativo. Em uma rede local, o usuario acessa o endereco IP do computador ou dispositivo que executa o servidor. Em uma evolucao futura, o servidor poderia ser publicado em uma rede externa ou substituido por uma aplicacao hospedada em um dispositivo local permanente.

## 2.2 PREMISSAS

As principais premissas do projeto sao:

- O ambiente de uso possui rede Wi-Fi 2,4 GHz disponivel.
- O ESP32 esta dentro do alcance do roteador sem fio.
- O sensor capacitivo e alimentado com tensao adequada ao modulo utilizado.
- O solo sera calibrado com dois pontos de referencia: seco e umido.
- O prototipo sera utilizado inicialmente em um vaso ou pequeno recipiente.
- O servidor web sera executado em computador conectado a mesma rede do ESP32.
- O usuario possui acesso a um navegador web em computador ou smartphone.
- O circuito eletronico ficara protegido de respingos e contato direto com agua.
- A decisao de rega sera indicativa, nao acionando bomba automaticamente nesta versao.
- O projeto prioriza baixo custo, didatica e independencia de plataformas fechadas.

## 2.3 ANALISE DE REQUISITOS

### Requisitos funcionais

- RF01: o sistema deve realizar leituras periodicas do sensor de umidade do solo.
- RF02: o sistema deve calcular uma media de amostras para reduzir oscilacoes de leitura.
- RF03: o sistema deve converter o valor bruto do sensor em uma estimativa percentual de umidade.
- RF04: o sistema deve classificar a condicao do solo como "necessita rega" ou "umidade adequada".
- RF05: o sistema deve transmitir os dados de leitura por Wi-Fi para um servidor web.
- RF06: o servidor deve receber leituras em formato JSON por endpoint HTTP.
- RF07: o servidor deve disponibilizar uma pagina web para consulta pelo usuario.
- RF08: a pagina web deve atualizar periodicamente as informacoes exibidas.
- RF09: a pagina web deve informar quando a ultima leitura estiver desatualizada.
- RF10: o sistema deve permitir ajuste dos parametros de calibracao e limiar no codigo.

### Requisitos nao funcionais

- RNF01: o sistema sera prototipado no microcontrolador ESP32.
- RNF02: o sistema sera prototipado em uma placa de desenvolvimento ESP32 DevKit ou equivalente.
- RNF03: o codigo da aplicacao embarcada sera escrito em linguagem C/C++.
- RNF04: sera utilizado o ambiente de desenvolvimento Arduino IDE ou derivado compativel.
- RNF05: o prototipo devera custar no maximo R$ 100,00 em componentes principais.
- RNF06: o prototipo devera consumir no maximo 300 mA durante operacao com Wi-Fi ativo.
- RNF07: o prototipo devera ter massa aproximada inferior a 150 g, desconsiderando vaso e solo.
- RNF08: o prototipo devera ter soma das dimensoes fisicas inferior a 300 mm para o conjunto eletronico principal.
- RNF09: o tempo entre uma leitura do ESP32 e a atualizacao da pagina devera ser inferior a 20 segundos em rede local estavel.
- RNF10: a comunicacao devera usar protocolos abertos, como Wi-Fi, HTTP e JSON.
- RNF11: a solucao nao devera exigir aplicativo comercial de terceiros.
- RNF12: o servidor web devera poder ser executado com bibliotecas padrao da linguagem Python.

### Regras de negocio

- RN01: se a umidade estimada for menor que o limiar configurado, a pagina devera indicar que a planta necessita de rega.
- RN02: se a umidade estimada for igual ou superior ao limiar configurado, a pagina devera indicar que a umidade esta adequada.
- RN03: se nenhuma leitura for recebida por periodo superior ao tempo maximo configurado, a pagina devera indicar que os dados estao desatualizados.
- RN04: o sistema devera armazenar ao menos a ultima leitura valida recebida.
- RN05: a decisao de rega devera ser apresentada como recomendacao ao usuario, sem acionamento automatico de atuadores nesta versao.

## 2.4 ARQUITETURA DE HARDWARE

A arquitetura de hardware e composta pelos seguintes blocos:

- ESP32 DevKit: unidade de processamento, aquisicao analogica e comunicacao Wi-Fi.
- Sensor capacitivo de umidade do solo: elemento de medicao inserido no substrato.
- Fonte de alimentacao USB 5 V: alimenta a placa ESP32 durante desenvolvimento.
- Cabos jumper: conectam alimentacao, referencia GND e sinal analogico.
- Caixa ou suporte plastico: protege a placa contra contato direto com agua.

Diagrama de blocos de hardware:

```text
+------------------+       Sinal analogico       +----------------------+
| Sensor capacitivo| ---------------------------> | ADC do ESP32 GPIO34 |
| VCC, GND, AOUT   |                              |                      |
+------------------+                              +----------+-----------+
                                                              |
                                                              v
                                                   +----------+-----------+
                                                   | Processamento local |
                                                   | Media + calibracao  |
                                                   +----------+-----------+
                                                              |
                                                              v
                                                   +----------+-----------+
                                                   | Radio Wi-Fi ESP32   |
                                                   +----------------------+
```

Conexoes previstas:

| Sensor capacitivo | ESP32 DevKit | Funcao |
| --- | --- | --- |
| VCC | 3V3 ou 5V conforme modulo | Alimentacao do sensor |
| GND | GND | Referencia eletrica |
| AOUT | GPIO34 | Entrada analogica ADC |

O GPIO34 foi escolhido por ser uma entrada analogica do ESP32. A leitura analogica do ESP32 e sensivel a variacoes de alimentacao, ruido e caracteristicas do sensor, por isso o projeto preve media de amostras e calibracao. Os valores de referencia de solo seco e solo umido devem ser obtidos experimentalmente antes da apresentacao final.

## 2.5 ARQUITETURA DE SOFTWARE

A arquitetura de software possui dois componentes: firmware embarcado e servidor web.

### Firmware embarcado

O firmware executado no ESP32 e responsavel por:

- conectar-se a rede Wi-Fi;
- configurar o pino analogico do sensor;
- realizar leituras periodicas;
- calcular a media de amostras;
- converter a leitura em porcentagem aproximada;
- avaliar o limiar de rega;
- enviar JSON ao servidor web por HTTP POST.

Fluxo simplificado do firmware:

```text
Inicio
  |
  v
Configurar Serial, Wi-Fi e pino analogico
  |
  v
Conectar ao roteador
  |
  v
Laco principal:
  - ler sensor N vezes
  - calcular media
  - converter para porcentagem
  - comparar com limiar
  - enviar JSON ao servidor
  - aguardar intervalo
```

### Servidor web

O servidor web e implementado em Python com bibliotecas padrao. Ele disponibiliza:

- `GET /`: pagina HTML de visualizacao;
- `POST /api/reading`: recebimento da leitura enviada pelo ESP32;
- `GET /api/status`: consulta da ultima leitura pela pagina.

Fluxo simplificado do servidor:

```text
Receber POST /api/reading
  |
  v
Validar JSON
  |
  v
Salvar ultima leitura em memoria
  |
  v
Responder OK ao ESP32

Pagina web:
  |
  v
Consultar /api/status periodicamente
  |
  v
Atualizar cartao visual com estado da planta
```

A interface web utiliza HTML, CSS e JavaScript simples. A atualizacao e feita por requisicoes periodicas, permitindo ao usuario acompanhar o estado em tempo quase real dentro do intervalo configurado.

## 2.6 LISTA DE MATERIAIS

Quadro 2 - Lista de materiais

| Item | Qtd. | Disponivel | Responsavel(is) | Custo estimado |
| --- | ---: | --- | --- | ---: |
| Placa ESP32 DevKit | 1 | A confirmar | Alunos | R$ 35,00 |
| Sensor capacitivo de umidade do solo | 1 | A confirmar | Alunos | R$ 15,00 |
| Cabos jumper macho-femea | 3 a 6 | A confirmar | Alunos | R$ 8,00 |
| Cabo USB para alimentacao/programacao | 1 | Sim | Alunos | R$ 0,00 |
| Caixa plastica ou suporte de protecao | 1 | A confirmar | Alunos | R$ 15,00 |
| Protoboard pequena (opcional) | 1 | A confirmar | Alunos | R$ 12,00 |
| Computador para servidor web | 1 | Sim | Alunos | R$ 0,00 |
| Roteador Wi-Fi ou rede local | 1 | Sim | Alunos/instituicao | R$ 0,00 |
| Total estimado | - | - | - | R$ 85,00 |

Os valores sao estimativas de varejo para componentes comuns no Brasil e devem ser atualizados conforme os itens efetivamente adquiridos.

---

# 3 DESENVOLVIMENTO

Este capitulo descreve a implementacao planejada e os artefatos de software disponibilizados junto ao relatorio. Como as medicoes fisicas dependem da montagem do prototipo e da calibracao no solo escolhido, os resultados experimentais devem ser complementados apos os testes presenciais.

## 3.1 IMPLEMENTACAO

Foram preparados dois componentes de software:

- `codigo/esp32_monitoramento_solo/esp32_monitoramento_solo.ino`: firmware para ESP32 em C/C++ no ambiente Arduino.
- `codigo/servidor_web/server.py`: servidor web simples em Python, sem frameworks externos.

### Fluxo de ferramentas

1. Abrir o arquivo `.ino` na Arduino IDE ou derivado.
2. Instalar o suporte de placas ESP32, caso ainda nao esteja instalado.
3. Selecionar a placa ESP32 Dev Module ou equivalente.
4. Ajustar `WIFI_SSID`, `WIFI_PASSWORD` e `SERVER_URL` no firmware.
5. Enviar o firmware para o ESP32 por USB.
6. Executar o servidor Python no computador da mesma rede.
7. Acessar a pagina web pelo navegador.

Comando previsto para executar o servidor:

```bash
python3 codigo/servidor_web/server.py --host 0.0.0.0 --port 8000
```

Exemplo de URL configurada no ESP32:

```cpp
const char* SERVER_URL = "http://192.168.0.10:8000/api/reading";
```

### Trecho representativo do firmware

```cpp
int readAverageRaw() {
  long total = 0;
  for (int i = 0; i < SAMPLE_COUNT; i++) {
    total += analogRead(SENSOR_PIN);
    delay(SAMPLE_DELAY_MS);
  }
  return total / SAMPLE_COUNT;
}

int moisturePercentFromRaw(int raw) {
  int percent = map(raw, DRY_RAW, WET_RAW, 0, 100);
  return constrain(percent, 0, 100);
}
```

Esse trecho faz a media de varias amostras e converte o valor bruto em porcentagem. Em sensores capacitivos comuns, o valor bruto tende a ser maior em solo seco e menor em solo umido, por isso os parametros `DRY_RAW` e `WET_RAW` devem ser calibrados.

### Trecho representativo do servidor

```python
def do_POST(self):
    if self.path != "/api/reading":
        self.send_error(404, "Endpoint nao encontrado")
        return

    payload = self._read_json()
    state.update(payload)
    self._send_json({"ok": True, "stored": state.latest})
```

O servidor recebe os dados em JSON, armazena a ultima leitura valida e fornece uma pagina para consulta. A abordagem usa bibliotecas padrao do Python, contribuindo para a independencia de plataformas fechadas.

### Uso de IA generativa

O texto do relatorio e os artefatos de codigo foram elaborados com apoio de ferramenta de IA generativa, a partir da descricao do projeto e dos requisitos do trabalho. Para uso academico, os autores devem revisar, compreender e validar todos os trechos antes da entrega e da apresentacao. A parte embarcada permanece em C/C++ e deve ser explicada pelos alunos, conforme exigido pela disciplina.

## 3.2 VERIFICACAO

O plano de verificacao relaciona cada requisito a um procedimento de teste e criterio de aceite. A coluna de resultado deve ser preenchida apos a montagem fisica do prototipo.

| Requisito | Procedimento de verificacao | Criterio de aceite | Resultado |
| --- | --- | --- | --- |
| RF01 | Observar no Serial Monitor a execucao periodica do loop de leitura | Leituras aparecem no intervalo configurado | A executar |
| RF02 | Comparar leituras individuais com media calculada | Media usa quantidade de amostras configurada | A executar |
| RF03 | Testar sensor em solo seco e umido | Porcentagem varia coerentemente entre 0% e 100% | A executar |
| RF04 | Ajustar limiar e simular valores abaixo/acima | Estado muda entre rega necessaria e umidade adequada | A executar |
| RF05 | Verificar logs do servidor ao receber POST | Servidor recebe JSON do ESP32 | A executar |
| RF06 | Enviar JSON manualmente para `/api/reading` | Servidor responde `ok: true` | Parcial: verificavel por software |
| RF07 | Acessar `GET /` pelo navegador | Pagina principal e carregada | Parcial: verificavel por software |
| RF08 | Observar atualizacao automatica da pagina | Dados mudam sem recarregar manualmente | A executar |
| RF09 | Interromper envio do ESP32 | Pagina indica dados desatualizados | A executar |
| RF10 | Alterar constantes de calibracao no firmware | Novo comportamento e refletido na leitura | A executar |
| RNF01-RNF04 | Conferir placa, linguagem e IDE usados | ESP32, C/C++ e Arduino IDE documentados | A executar |
| RNF05 | Somar custos reais dos componentes | Total menor ou igual a R$ 100,00 | A executar |
| RNF06 | Medir corrente com multimetro em serie | Corrente menor ou igual a 300 mA | A executar |
| RNF09 | Medir tempo entre leitura e atualizacao da pagina | Atualizacao menor que 20 s | A executar |
| RNF10-RNF12 | Conferir protocolos e dependencias | Wi-Fi, HTTP, JSON e Python padrao | Parcial: atendido no codigo |

Testes recomendados:

- Teste de solo seco: deixar o sensor fora do solo ou em substrato seco, registrar valor bruto e percentual.
- Teste de solo umido: umedecer o solo gradualmente, registrar reducao ou aumento do valor conforme sensor.
- Teste de limiar: configurar limiar em 35% e verificar se a indicacao de rega aparece abaixo desse valor.
- Teste de rede: desconectar o ESP32 ou encerrar o firmware e verificar aviso de dados desatualizados.
- Teste de usabilidade: acessar a pagina pelo celular e verificar clareza da mensagem.

## 3.3 RESULTADOS

Os resultados experimentais definitivos deverao ser coletados apos a montagem do prototipo. Para evitar conclusoes sem evidencia fisica, este relatorio apresenta os resultados esperados e a tabela que deve ser preenchida na demonstracao.

Tabela 1 - Resultados a coletar

| Experimento | Valor esperado | Valor obtido |
| --- | --- | --- |
| Leitura bruta em solo seco | Proxima ao parametro `DRY_RAW` | A medir |
| Leitura bruta em solo umido | Proxima ao parametro `WET_RAW` | A medir |
| Tempo de atualizacao na pagina | Menor que 20 s | A medir |
| Custo total do prototipo | Menor que R$ 100,00 | A confirmar |
| Corrente com Wi-Fi ativo | Menor que 300 mA | A medir |
| Indicacao visual no navegador | Clara e atualizada | A verificar |

Mesmo antes da montagem, e possivel validar parcialmente a arquitetura de software: o servidor web pode ser executado em um computador comum, receber dados JSON simulados e atualizar a pagina. A etapa de hardware devera confirmar a faixa real de leitura do sensor e ajustar os parametros de calibracao.

---

# 4 CONSIDERACOES FINAIS / CONCLUSOES

O projeto proposto atende ao objetivo de desenvolver um prototipo de sistema embarcado com comunicacao sem fio e interface acessivel ao usuario. A escolha do ESP32 reduz custo e complexidade, pois integra processamento, ADC e Wi-Fi em uma unica placa. O sensor capacitivo de umidade do solo e adequado ao contexto por apresentar maior resistencia a corrosao do que sensores resistivos simples. O servidor web em Python e a pagina acessada por navegador reforcam a independencia de aplicativos comerciais.

As principais limitacoes previstas estao relacionadas a calibracao e a variabilidade do solo. Diferentes substratos podem produzir leituras diferentes para a mesma quantidade de agua, exigindo ajuste dos valores de referencia. Alem disso, o prototipo precisa de protecao fisica contra umidade, pois o ESP32 nao deve ficar exposto a respingos ou contato direto com agua.

Como trabalhos futuros, podem ser desenvolvidos: acionamento automatico de bomba por rele ou MOSFET, historico de leituras em banco de dados, graficos de umidade ao longo do tempo, suporte a multiplas plantas, alimentacao por bateria com modo de baixo consumo, notificacoes por e-mail ou mensagem e calibracao guiada pela propria interface web.

Conclui-se que a solucao e tecnicamente viavel como prova de conceito para a disciplina, apresenta baixo custo estimado e demonstra conceitos relevantes de sistemas embarcados: sensoriamento, processamento local, comunicacao sem fio, protocolos web e interface com usuario.

---

# REFERENCIAS

CEPEA; IBRAFLOR. Relatorio flores e plantas ornamentais: 2024. Piracicaba: Centro de Estudos Avancados em Economia Aplicada; Instituto Brasileiro de Floricultura, 2024. Disponivel em: https://www.cepea.org.br/br/pib-da-cadeia-de-flores-e-plantas-ornamentais.aspx. Acesso em: 12 jun. 2026.

EMBRAPA. Sistema Gasoso de Controle de Irrigacao - Irrigas. Brasilia: Empresa Brasileira de Pesquisa Agropecuaria, 2026. Disponivel em: https://www.embrapa.br/busca-de-solucoes-tecnologicas/-/produto-servico/572/sistema-gasoso-de-controle-de-irrigacao---irrigas. Acesso em: 12 jun. 2026.

ESPRESSIF SYSTEMS. ESP32 Series Datasheet: 2.4 GHz Wi-Fi + Bluetooth + Bluetooth LE SoC. Version 5.2. Shanghai: Espressif Systems, 2025. Disponivel em: https://documentation.espressif.com/esp32_datasheet_en.pdf. Acesso em: 12 jun. 2026.

FAO. Water for sustainable food and agriculture. Rome: Food and Agriculture Organization of the United Nations, 2017. Disponivel em: https://openknowledge.fao.org/items/0a27a4a7-6e5c-4e9f-9a10-93db09441230. Acesso em: 12 jun. 2026.

UNESCO. United Nations World Water Development Report 2024: water for prosperity and peace. Paris: UNESCO, 2024. Disponivel em: https://www.unesco.org/reports/wwdr/en/2024. Acesso em: 12 jun. 2026.
