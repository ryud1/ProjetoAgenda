# Sistema embarcado de monitoramento de umidade do solo

Protótipo acadêmico para a disciplina Projeto de Sistemas Embarcados. O projeto
usa um ESP32 conectado a um sensor capacitivo de umidade do solo e envia as
leituras por Wi-Fi para um servidor web simples, permitindo que o usuário veja
no navegador se a planta necessita de rega.

## Arquivos principais

- `relatorio/relatorio_monitoramento_solo.md`: relatório editável conforme o modelo disponibilizado.
- `relatorio/relatorio_monitoramento_solo.pdf`: versão em PDF para entrega.
- `relatorio/gerar_pdf.py`: gerador de PDF sem dependências externas.
- `codigo/esp32_monitoramento_solo/esp32_monitoramento_solo.ino`: firmware do ESP32.
- `codigo/servidor_web/server.py`: servidor web local em Python.

## Execução do servidor web

```bash
python3 codigo/servidor_web/server.py --host 0.0.0.0 --port 8000
```

Depois disso, configure o `SERVER_URL` no firmware do ESP32 com o IP do
computador que está executando o servidor, por exemplo:

```cpp
const char* SERVER_URL = "http://192.168.0.10:8000/api/reading";
```

## Gerar novamente o PDF

```bash
python3 relatorio/gerar_pdf.py \
  relatorio/relatorio_monitoramento_solo.md \
  relatorio/relatorio_monitoramento_solo.pdf
```
