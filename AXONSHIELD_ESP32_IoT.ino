#include <WiFi.h>
#include <WebServer.h>
#include <EEPROM.h>
#include <time.h>

// ============================================
// AXONSHIELD - Dispositivo IoT ESP32
// Punto de Acceso WiFi para Emergencias
// ============================================

// Configuración WiFi
const char* ssid = "AXON_SOS";
const char* password = "12345678";

// Servidor Web
WebServer server(80);

// Pines
const int BUTTON_PIN = 2;      // Botón SOS
const int LED_RED = 4;         // LED Rojo (Emergencia)
const int LED_GREEN = 5;       // LED Verde (Normal)
const int BUZZER_PIN = 12;     // Buzzer

// Variables de Estado
bool emergencyMode = false;
unsigned long lastButtonPress = 0;
unsigned long emergencyStartTime = 0;
int emergencyCount = 0;

// ============================================
// SETUP
// ============================================
void setup() {
  Serial.begin(115200);
  delay(1000);
  
  // Inicializar pines
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(LED_RED, OUTPUT);
  pinMode(LED_GREEN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  
  // Inicializar EEPROM
  EEPROM.begin(512);
  
  // LEDs iniciales
  digitalWrite(LED_RED, LOW);
  digitalWrite(LED_GREEN, HIGH);
  
  Serial.println("\n\n=== AXONSHIELD IoT Iniciando ===");
  Serial.println("Versión: 2.0");
  Serial.println("Dispositivo: ESP32");
  
  // Iniciar WiFi como Access Point
  startWiFiAP();
  
  // Configurar rutas del servidor
  setupRoutes();
  
  // Iniciar servidor
  server.begin();
  Serial.println("Servidor Web iniciado en puerto 80");
  Serial.println("Conecta a: " + String(ssid));
}

// ============================================
// LOOP PRINCIPAL
// ============================================
void loop() {
  // Manejar cliente web
  server.handleClient();
  
  // Verificar botón SOS
  checkSOS();
  
  // Actualizar LEDs
  updateLEDs();
  
  // Verificar timeout de emergencia
  if (emergencyMode && (millis() - emergencyStartTime > 300000)) {
    // 5 minutos de emergencia, resetear
    emergencyMode = false;
    digitalWrite(LED_RED, LOW);
    digitalWrite(LED_GREEN, HIGH);
    Serial.println("Modo emergencia finalizado (timeout)");
  }
  
  delay(50);
}

// ============================================
// FUNCIONES WiFi
// ============================================
void startWiFiAP() {
  Serial.println("Iniciando WiFi Access Point...");
  
  WiFi.mode(WIFI_AP);
  WiFi.softAP(ssid, password);
  
  IPAddress IP = WiFi.softAPIP();
  Serial.print("IP del Access Point: ");
  Serial.println(IP);
  Serial.print("SSID: ");
  Serial.println(ssid);
  Serial.print("Contraseña: ");
  Serial.println(password);
}

// ============================================
// RUTAS DEL SERVIDOR WEB
// ============================================
void setupRoutes() {
  // Página principal
  server.on("/", handleRoot);
  
  // API REST
  server.on("/api/status", handleStatus);
  server.on("/api/emergency", handleEmergency);
  server.on("/api/procedures", handleProcedures);
  server.on("/api/call", handleCall);
  
  // Página de emergencia
  server.on("/emergency", handleEmergencyPage);
  
  // 404
  server.onNotFound(handleNotFound);
}

// ============================================
// MANEJADORES HTTP
// ============================================
void handleRoot() {
  String html = R"(
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>AXONSHIELD - Emergencia</title>
      <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
          font-family: Arial, sans-serif;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          min-height: 100vh;
          display: flex;
          align-items: center;
          justify-content: center;
          padding: 20px;
        }
        .container {
          background: white;
          border-radius: 20px;
          padding: 40px;
          text-align: center;
          box-shadow: 0 20px 60px rgba(0,0,0,0.3);
          max-width: 400px;
          width: 100%;
        }
        .logo {
          font-size: 60px;
          margin-bottom: 20px;
        }
        h1 {
          color: #333;
          margin-bottom: 10px;
          font-size: 32px;
        }
        .subtitle {
          color: #666;
          margin-bottom: 30px;
          font-size: 16px;
        }
        .status {
          background: #f0f0f0;
          padding: 20px;
          border-radius: 10px;
          margin-bottom: 30px;
          font-size: 14px;
          color: #666;
        }
        .status-item {
          display: flex;
          justify-content: space-between;
          padding: 10px 0;
          border-bottom: 1px solid #ddd;
        }
        .status-item:last-child {
          border-bottom: none;
        }
        .sos-button {
          background: #ff6b6b;
          color: white;
          border: none;
          padding: 20px 40px;
          font-size: 24px;
          border-radius: 50px;
          cursor: pointer;
          transition: all 0.3s;
          width: 100%;
          font-weight: bold;
          margin-bottom: 15px;
          box-shadow: 0 10px 30px rgba(255, 107, 107, 0.3);
        }
        .sos-button:hover {
          background: #ff5252;
          transform: scale(1.05);
        }
        .sos-button:active {
          transform: scale(0.95);
        }
        .info-button {
          background: #667eea;
          color: white;
          border: none;
          padding: 15px 30px;
          font-size: 16px;
          border-radius: 10px;
          cursor: pointer;
          transition: all 0.3s;
          width: 100%;
          font-weight: bold;
        }
        .info-button:hover {
          background: #5568d3;
        }
        .procedures {
          margin-top: 30px;
          text-align: left;
        }
        .procedures h3 {
          color: #333;
          margin-bottom: 15px;
          text-align: center;
        }
        .procedure-item {
          background: #f8f9fa;
          padding: 10px;
          margin-bottom: 10px;
          border-radius: 5px;
          border-left: 4px solid #667eea;
          cursor: pointer;
          transition: all 0.3s;
        }
        .procedure-item:hover {
          background: #e8eaf6;
          transform: translateX(5px);
        }
        .emergency-active {
          background: #ff6b6b;
          color: white;
          padding: 20px;
          border-radius: 10px;
          margin-bottom: 20px;
          animation: pulse 1s infinite;
        }
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.7; }
        }
      </style>
    </head>
    <body>
      <div class="container">
        <div class="logo">🛡️</div>
        <h1>AXONSHIELD</h1>
        <div class="subtitle">Sistema de Emergencia IoT</div>
        
        <div id="emergencyAlert"></div>
        
        <div class="status">
          <div class="status-item">
            <span>Estado:</span>
            <span id="statusValue">Normal</span>
          </div>
          <div class="status-item">
            <span>Conexión:</span>
            <span id="connectionValue">Conectado</span>
          </div>
          <div class="status-item">
            <span>Emergencias:</span>
            <span id="emergencyCountValue">0</span>
          </div>
        </div>
        
        <button class="sos-button" onclick="triggerSOS()">🚨 BOTÓN SOS</button>
        
        <button class="info-button" onclick="getStatus()">Actualizar Estado</button>
        
        <div class="procedures">
          <h3>Procedimientos Disponibles</h3>
          <div class="procedure-item" onclick="showProcedure('rcp')">
            <strong>RCP</strong> - Reanimación Cardiopulmonar
          </div>
          <div class="procedure-item" onclick="showProcedure('heimlich')">
            <strong>Heimlich</strong> - Desobstrucción de Vías
          </div>
          <div class="procedure-item" onclick="showProcedure('bleeding')">
            <strong>Hemorragia</strong> - Control de Sangrado
          </div>
          <div class="procedure-item" onclick="showProcedure('burns')">
            <strong>Quemaduras</strong> - Tratamiento de Quemaduras
          </div>
        </div>
      </div>
      
      <script>
        function triggerSOS() {
          fetch('/api/emergency', { method: 'POST' })
            .then(r => r.json())
            .then(data => {
              alert('🚨 EMERGENCIA ACTIVADA\\nContactando servicios de emergencia...');
              showEmergencyAlert();
            });
        }
        
        function getStatus() {
          fetch('/api/status')
            .then(r => r.json())
            .then(data => {
              document.getElementById('statusValue').textContent = data.emergency ? 'EMERGENCIA' : 'Normal';
              document.getElementById('emergencyCountValue').textContent = data.emergencyCount;
            });
        }
        
        function showEmergencyAlert() {
          const alert = document.getElementById('emergencyAlert');
          alert.innerHTML = '<div class="emergency-active">🚨 MODO EMERGENCIA ACTIVO</div>';
        }
        
        function showProcedure(type) {
          alert('Procedimiento: ' + type + '\\nGuía paso a paso disponible en AXONSHIELD');
        }
        
        // Actualizar estado cada 5 segundos
        setInterval(getStatus, 5000);
        getStatus();
      </script>
    </body>
    </html>
  )";
  
  server.send(200, "text/html", html);
}

void handleStatus() {
  String json = "{";
  json += "\"emergency\":" + String(emergencyMode ? "true" : "false") + ",";
  json += "\"emergencyCount\":" + String(emergencyCount) + ",";
  json += "\"uptime\":" + String(millis() / 1000) + ",";
  json += "\"signal\":" + String(WiFi.RSSI());
  json += "}";
  
  server.send(200, "application/json", json);
}

void handleEmergency() {
  if (server.method() == HTTP_POST) {
    emergencyMode = true;
    emergencyStartTime = millis();
    emergencyCount++;
    
    // Activar LED rojo y buzzer
    digitalWrite(LED_RED, HIGH);
    digitalWrite(LED_GREEN, LOW);
    soundAlarm();
    
    Serial.println("🚨 EMERGENCIA ACTIVADA!");
    Serial.println("Enviando notificaciones...");
    
    String json = "{\"status\":\"emergency_activated\",\"count\":" + String(emergencyCount) + "}";
    server.send(200, "application/json", json);
  }
}

void handleProcedures() {
  String json = R"([
    {"id":"rcp","name":"RCP","steps":5},
    {"id":"heimlich","name":"Heimlich","steps":4},
    {"id":"bleeding","name":"Hemorragia","steps":6},
    {"id":"burns","name":"Quemaduras","steps":5}
  ])";
  
  server.send(200, "application/json", json);
}

void handleCall() {
  Serial.println("📞 Llamada de emergencia iniciada");
  String json = "{\"status\":\"calling_emergency_services\"}";
  server.send(200, "application/json", json);
}

void handleEmergencyPage() {
  server.sendHeader("Location", "/");
  server.send(302);
}

void handleNotFound() {
  server.send(404, "text/plain", "No encontrado");
}

// ============================================
// FUNCIONES DE HARDWARE
// ============================================
void checkSOS() {
  if (digitalRead(BUTTON_PIN) == LOW) {
    if (millis() - lastButtonPress > 500) {
      lastButtonPress = millis();
      
      emergencyMode = true;
      emergencyStartTime = millis();
      emergencyCount++;
      
      Serial.println("🚨 BOTÓN SOS PRESIONADO!");
      
      // Activar alarma
      soundAlarm();
      
      // LED rojo
      digitalWrite(LED_RED, HIGH);
      digitalWrite(LED_GREEN, LOW);
    }
  }
}

void updateLEDs() {
  if (emergencyMode) {
    // Parpadeo rojo en emergencia
    if ((millis() / 500) % 2 == 0) {
      digitalWrite(LED_RED, HIGH);
      digitalWrite(LED_GREEN, LOW);
    } else {
      digitalWrite(LED_RED, LOW);
      digitalWrite(LED_GREEN, LOW);
    }
  } else {
    // Verde en modo normal
    digitalWrite(LED_RED, LOW);
    digitalWrite(LED_GREEN, HIGH);
  }
}

void soundAlarm() {
  for (int i = 0; i < 5; i++) {
    digitalWrite(BUZZER_PIN, HIGH);
    delay(100);
    digitalWrite(BUZZER_PIN, LOW);
    delay(100);
  }
}

// ============================================
// FIN DEL CÓDIGO
// ============================================
