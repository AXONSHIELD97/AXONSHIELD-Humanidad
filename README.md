# 🛡️ AXONSHIELD - Cuidado y Bienestar de la Humanidad

**Versión:** 1.1  
**Marca:** AXON  
**Desarrollador:** Ángel Antonio Carmona García  
**Email:** ac7280220@gmail.com  
**Licencia:** Propietaria - AXON  

---

## 📋 Descripción

**AXONSHIELD** es una aplicación integral de **primeros auxilios y seguridad personal** diseñada para empoderar a las personas con conocimiento médico de emergencia accesible, práctico y confiable.

Nuestra misión es **salvar vidas** proporcionando guías paso a paso de primeros auxilios, monitoreo de salud y respuesta rápida ante emergencias.

---

## ✨ Características Principales

### 🏥 Primeros Auxilios
- **8 procedimientos médicos** de emergencia
- Guías paso a paso detalladas
- Instrucciones claras y precisas
- Acceso sin conexión a internet

### 👥 Gestión de Usuarios
- Registro seguro con autenticación
- Perfiles personalizados
- Historial de actividad

### 💳 Sistema de Suscripciones
- **FREE:** Primeros auxilios básicos
- **VIP:** Procedimientos avanzados ($9.99/mes)
- **GOLDEN:** Acceso completo ($29.99/mes)

### 📊 Panel de Administrador
- Gestión de usuarios
- Seguimiento de suscripciones
- Historial de pagos
- Estadísticas en tiempo real

---

## 🚀 Instalación Rápida

### Requisitos
- **Dispositivo:** Android 10+
- **App:** PyDroid 3
- **Espacio:** 50 MB

### Pasos

1. **Instalar PyDroid 3**
   ```bash
   Google Play Store → Buscar "PyDroid 3" → Instalar
   ```

2. **Descargar AXONSHIELD**
   ```bash
   Descarga: AXONSHIELD_PyDroid3.py
   ```

3. **Importar en PyDroid 3**
   ```bash
   PyDroid 3 → (+) → Abrir archivo → Seleccionar AXONSHIELD_PyDroid3.py
   ```

4. **Ejecutar**
   ```bash
   Toca: ▶ Run (triángulo verde)
   ```

---

## 📚 Primeros Auxilios Incluidos

### Nivel FREE (Básico)
1. **RCP - Reanimación Cardiopulmonar**
   - Procedimiento de emergencia para personas inconscientes
   - 8 pasos detallados

2. **Maniobra de Heimlich**
   - Desalojar objeto atragantado
   - Técnica paso a paso

3. **Control de Hemorragias**
   - Detener sangrado severo
   - Procedimiento de emergencia

4. **Quemaduras**
   - Tratamiento de quemaduras
   - Primeros auxilios inmediatos

### Nivel VIP (Avanzado)
5. **Fracturas y Esguinces**
   - Inmovilización de lesiones
   - Cuidado especializado

6. **Shock Hipovolémico**
   - Respuesta a pérdida severa de sangre
   - Procedimiento crítico

### Nivel GOLDEN (Completo)
7. **Intoxicación**
   - Manejo de envenenamiento
   - Procedimiento de emergencia

8. **Infarto Agudo**
   - Reconocimiento de ataque cardíaco
   - Respuesta inmediata

---

## 💰 Precios y Planes

| Plan | Precio | Procedimientos | Acceso |
|------|--------|-----------------|--------|
| **FREE** | $0.00/mes | 4 básicos | Ilimitado |
| **VIP** | $9.99/mes | 6 avanzados | Ilimitado |
| **GOLDEN** | $29.99/mes | 8 completos | Ilimitado |

---

## 🔐 Seguridad

- **Autenticación:** SHA-256 hashing
- **Base de datos:** SQLite local
- **Privacidad:** Datos almacenados localmente
- **Encriptación:** Contraseñas hasheadas

---

## 📱 Plataformas Soportadas

- ✅ Android 10+ (PyDroid 3)
- ✅ Moto G Stylus 5G 2023
- ✅ Cualquier dispositivo Android con PyDroid 3

---

## 📖 Documentación

- **[Guía de Instalación](INSTRUCCIONES_PYDROID3.md)** - Paso a paso completo
- **[Guía Rápida](GUIA_RAPIDA_AXONSHIELD.txt)** - Referencia rápida
- **[API Reference](docs/API.md)** - Referencia técnica

---

## 👤 Cuentas de Prueba

### Usuario Normal
```
Email: usuario@gmail.com
Contraseña: 123456
```

### Administrador (Fundador)
```
Email: ac7280220@gmail.com
Contraseña: 123456
```

---

## 🛠️ Estructura del Proyecto

```
AXONSHIELD/
├── AXONSHIELD_PyDroid3.py          # Aplicación principal
├── README.md                         # Este archivo
├── INSTRUCCIONES_PYDROID3.md        # Guía de instalación
├── GUIA_RAPIDA_AXONSHIELD.txt       # Referencia rápida
├── docs/
│   ├── API.md                       # Referencia técnica
│   ├── DATABASE.md                  # Esquema de BD
│   └── FEATURES.md                  # Características detalladas
└── LICENSE                          # Licencia propietaria
```

---

## 💾 Base de Datos

### Tablas Principales

**usuarios**
- id (INTEGER PRIMARY KEY)
- nombre (TEXT UNIQUE)
- email (TEXT UNIQUE)
- password (TEXT - SHA-256)
- version (TEXT)
- es_admin (INTEGER)
- fecha_registro (TEXT)

**suscripciones**
- id (INTEGER PRIMARY KEY)
- usuario_id (INTEGER)
- version (TEXT)
- fecha_inicio (TEXT)
- fecha_fin (TEXT)
- precio (REAL)
- metodo_pago (TEXT)
- estado (TEXT)

**primeros_auxilios**
- id (INTEGER PRIMARY KEY)
- titulo (TEXT)
- descripcion (TEXT)
- pasos (TEXT)
- version_minima (TEXT)

**pagos**
- id (INTEGER PRIMARY KEY)
- usuario_id (INTEGER)
- monto (REAL)
- metodo (TEXT)
- estado (TEXT)
- fecha (TEXT)
- transaccion_id (TEXT)

---

## 🔄 Flujo de Uso

```
1. Inicio
   ↓
2. Registrarse / Iniciar Sesión
   ↓
3. Ver Primeros Auxilios
   ↓
4. Seleccionar Procedimiento
   ↓
5. Leer Guía Paso a Paso
   ↓
6. (Opcional) Actualizar Suscripción
   ↓
7. (Admin) Gestionar Sistema
```

---

## 🎯 Roadmap

### v1.1 (Actual)
- ✅ Primeros auxilios básicos
- ✅ Sistema de suscripciones
- ✅ Panel de administrador
- ✅ PyDroid 3 compatible

### v1.2 (Próximo)
- 🔄 Interfaz mejorada
- 🔄 Más procedimientos
- 🔄 Notificaciones
- 🔄 Historial de consultas

### v2.0 (Fusión)
- 🔄 Integración con AXONSHIELD-Militar
- 🔄 Backend C.P.AI
- 🔄 Mesh Network
- 🔄 Monitoreo de salud

---

## 📞 Contacto y Soporte

- **Desarrollador:** Ángel Antonio Carmona García
- **Email:** ac7280220@gmail.com
- **Marca:** AXON
- **Website:** [En desarrollo]

---

## 📄 Licencia

**Licencia Propietaria - AXON**

Este software es propiedad de Ángel Antonio Carmona García y la marca AXON. 
Todos los derechos reservados.

---

## 🙏 Agradecimientos

Desarrollado con dedicación para el **cuidado y bienestar de la humanidad**.

---

**¡Gracias por usar AXONSHIELD!**

*Salvando vidas, una guía a la vez.*
