#!/usr/bin/env python3
"""Servidor web simples para monitoramento de umidade do solo."""

from __future__ import annotations

import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any


STALE_AFTER_SECONDS = 60


class ReadingState:
    def __init__(self) -> None:
        self.latest: dict[str, Any] | None = None
        self.updated_at: float | None = None

    def update(self, payload: dict[str, Any]) -> None:
        moisture = int(payload.get("moisturePercent", 0))
        raw = int(payload.get("raw", 0))
        needs_water = bool(payload.get("needsWater", moisture < 35))

        self.latest = {
            "raw": raw,
            "moisturePercent": max(0, min(100, moisture)),
            "needsWater": needs_water,
            "uptimeMs": int(payload.get("uptimeMs", 0)),
        }
        self.updated_at = time.time()

    def snapshot(self) -> dict[str, Any]:
        now = time.time()
        age_seconds = None if self.updated_at is None else round(now - self.updated_at, 1)
        stale = self.updated_at is None or age_seconds > STALE_AFTER_SECONDS

        return {
            "latest": self.latest,
            "updatedAt": self.updated_at,
            "ageSeconds": age_seconds,
            "stale": stale,
            "staleAfterSeconds": STALE_AFTER_SECONDS,
        }


state = ReadingState()


HTML_PAGE = """<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Monitoramento de Umidade do Solo</title>
  <style>
    :root {
      color-scheme: light dark;
      font-family: Arial, Helvetica, sans-serif;
    }
    body {
      align-items: center;
      background: #edf7ed;
      color: #173b1a;
      display: flex;
      justify-content: center;
      margin: 0;
      min-height: 100vh;
      padding: 24px;
    }
    main {
      background: #ffffff;
      border-radius: 18px;
      box-shadow: 0 18px 45px rgba(20, 75, 30, 0.18);
      max-width: 760px;
      padding: 32px;
      width: 100%;
    }
    h1 {
      margin: 0 0 8px;
    }
    .status {
      border-radius: 16px;
      font-size: 1.35rem;
      font-weight: 700;
      margin: 24px 0;
      padding: 22px;
      text-align: center;
    }
    .ok {
      background: #d9f8df;
      color: #146c2e;
    }
    .warn {
      background: #fff0d0;
      color: #8a4a00;
    }
    .stale {
      background: #eeeeee;
      color: #555555;
    }
    dl {
      display: grid;
      gap: 10px 18px;
      grid-template-columns: minmax(120px, 1fr) 2fr;
    }
    dt {
      font-weight: 700;
    }
    dd {
      margin: 0;
    }
    .bar {
      background: #e7e7e7;
      border-radius: 999px;
      height: 18px;
      overflow: hidden;
    }
    .bar span {
      background: linear-gradient(90deg, #f2b84b, #36a852);
      display: block;
      height: 100%;
      transition: width 0.2s ease;
    }
    footer {
      color: #5f6f61;
      font-size: 0.9rem;
      margin-top: 28px;
    }
  </style>
</head>
<body>
  <main>
    <h1>Monitoramento de Umidade do Solo</h1>
    <p>Leitura recebida do ESP32 por Wi-Fi.</p>

    <div id="status" class="status stale">Aguardando leitura do sensor...</div>

    <dl>
      <dt>Umidade estimada</dt>
      <dd><strong id="moisture">--</strong></dd>
      <dt>Nivel</dt>
      <dd><div class="bar"><span id="bar" style="width: 0%"></span></div></dd>
      <dt>Valor bruto ADC</dt>
      <dd id="raw">--</dd>
      <dt>Idade da leitura</dt>
      <dd id="age">--</dd>
      <dt>Uptime do ESP32</dt>
      <dd id="uptime">--</dd>
    </dl>

    <footer>
      Esta pagina consulta <code>/api/status</code> periodicamente e nao depende de aplicativo comercial.
    </footer>
  </main>

  <script>
    function formatUptime(ms) {
      if (!Number.isFinite(ms)) return "--";
      const seconds = Math.floor(ms / 1000);
      const minutes = Math.floor(seconds / 60);
      return `${minutes} min ${seconds % 60} s`;
    }

    async function refresh() {
      const response = await fetch("/api/status", { cache: "no-store" });
      const data = await response.json();
      const latest = data.latest;
      const status = document.getElementById("status");

      if (!latest) {
        status.className = "status stale";
        status.textContent = "Aguardando leitura do sensor...";
        return;
      }

      const moisture = latest.moisturePercent;
      document.getElementById("moisture").textContent = `${moisture}%`;
      document.getElementById("bar").style.width = `${moisture}%`;
      document.getElementById("raw").textContent = latest.raw;
      document.getElementById("age").textContent = data.ageSeconds === null ? "--" : `${data.ageSeconds} s`;
      document.getElementById("uptime").textContent = formatUptime(latest.uptimeMs);

      if (data.stale) {
        status.className = "status stale";
        status.textContent = "Dados desatualizados: verifique o ESP32 ou a rede Wi-Fi.";
      } else if (latest.needsWater) {
        status.className = "status warn";
        status.textContent = "A planta necessita de rega.";
      } else {
        status.className = "status ok";
        status.textContent = "Umidade adequada no momento.";
      }
    }

    refresh();
    setInterval(refresh, 2000);
  </script>
</body>
</html>
"""


class SoilMonitorHandler(BaseHTTPRequestHandler):
    server_version = "SoilMonitor/1.0"

    def do_GET(self) -> None:
        if self.path == "/":
            self._send_html(HTML_PAGE)
            return

        if self.path == "/api/status":
            self._send_json(state.snapshot())
            return

        self.send_error(404, "Endpoint nao encontrado")

    def do_POST(self) -> None:
        if self.path != "/api/reading":
            self.send_error(404, "Endpoint nao encontrado")
            return

        try:
            payload = self._read_json()
            state.update(payload)
        except (ValueError, TypeError) as exc:
            self.send_error(400, f"JSON invalido: {exc}")
            return

        self._send_json({"ok": True, "stored": state.latest})

    def log_message(self, format: str, *args: Any) -> None:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {self.address_string()} - {format % args}")

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            raise ValueError("corpo vazio")

        raw_body = self.rfile.read(length)
        payload = json.loads(raw_body.decode("utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("objeto JSON esperado")

        return payload

    def _send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html: str, status: int = 200) -> None:
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Servidor web para leituras de umidade do solo.")
    parser.add_argument("--host", default="0.0.0.0", help="Endereco de escuta do servidor.")
    parser.add_argument("--port", type=int, default=8000, help="Porta HTTP do servidor.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    server = ThreadingHTTPServer((args.host, args.port), SoilMonitorHandler)
    print(f"Servidor iniciado em http://{args.host}:{args.port}")
    print("Configure o ESP32 para enviar POST para /api/reading.")
    server.serve_forever()


if __name__ == "__main__":
    main()
