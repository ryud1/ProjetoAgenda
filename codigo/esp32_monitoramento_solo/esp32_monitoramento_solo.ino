#include <HTTPClient.h>
#include <WiFi.h>

// Ajuste estes valores antes de enviar o firmware para a placa.
const char* WIFI_SSID = "NOME_DA_REDE";
const char* WIFI_PASSWORD = "SENHA_DA_REDE";
const char* SERVER_URL = "http://192.168.0.10:8000/api/reading";

const int SENSOR_PIN = 34;
const int SAMPLE_COUNT = 20;
const int SAMPLE_DELAY_MS = 10;
const unsigned long SEND_INTERVAL_MS = 15000;

// Calibre estes valores com o sensor no solo seco e no solo bem umido.
const int DRY_RAW = 3200;
const int WET_RAW = 1400;
const int WATER_THRESHOLD_PERCENT = 35;

unsigned long lastSendAt = 0;

void connectWifi() {
  if (WiFi.status() == WL_CONNECTED) {
    return;
  }

  Serial.print("Conectando ao Wi-Fi");
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.print("Conectado. IP do ESP32: ");
  Serial.println(WiFi.localIP());
}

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

bool postReading(int raw, int moisturePercent, bool needsWater) {
  if (WiFi.status() != WL_CONNECTED) {
    return false;
  }

  HTTPClient http;
  http.begin(SERVER_URL);
  http.addHeader("Content-Type", "application/json");

  String payload = "{";
  payload += "\"raw\":";
  payload += raw;
  payload += ",\"moisturePercent\":";
  payload += moisturePercent;
  payload += ",\"needsWater\":";
  payload += needsWater ? "true" : "false";
  payload += ",\"uptimeMs\":";
  payload += millis();
  payload += "}";

  int statusCode = http.POST(payload);
  Serial.print("POST ");
  Serial.print(SERVER_URL);
  Serial.print(" -> HTTP ");
  Serial.println(statusCode);
  http.end();

  return statusCode >= 200 && statusCode < 300;
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  analogReadResolution(12);
  pinMode(SENSOR_PIN, INPUT);
  connectWifi();
}

void loop() {
  connectWifi();

  unsigned long now = millis();
  if (now - lastSendAt < SEND_INTERVAL_MS) {
    delay(200);
    return;
  }
  lastSendAt = now;

  int raw = readAverageRaw();
  int moisturePercent = moisturePercentFromRaw(raw);
  bool needsWater = moisturePercent < WATER_THRESHOLD_PERCENT;

  Serial.print("Leitura bruta: ");
  Serial.print(raw);
  Serial.print(" | Umidade: ");
  Serial.print(moisturePercent);
  Serial.print("% | Estado: ");
  Serial.println(needsWater ? "necessita rega" : "umidade adequada");

  if (!postReading(raw, moisturePercent, needsWater)) {
    Serial.println("Falha ao enviar leitura ao servidor.");
  }
}
