# AXONSHIELD v1.1 - Guía de Instalación en PyDroid 3

## 📱 Requisitos
- **Dispositivo:** Moto G Stylus 5G 2023 (Android 14)
- **App:** PyDroid 3 (descargada desde Play Store)
- **Espacio:** ~50 MB libres
- **Conexión:** Internet (solo para descargar)

---

## 🚀 Paso 1: Descargar PyDroid 3

1. Abre **Google Play Store** en tu Moto G
2. Busca **"PyDroid 3"**
3. Descarga e instala la app (desarrollador: Vyacheslav Egorov)
4. Abre PyDroid 3

---

## 📥 Paso 2: Obtener el Archivo AXONSHIELD

### Opción A: Descarga directa (Recomendado)

1. En tu Moto G, abre un navegador (Chrome, Firefox, etc.)
2. Descarga el archivo: `AXONSHIELD_PyDroid3.py`
3. Guarda el archivo en una carpeta accesible (ej: Downloads, Documents)

### Opción B: Transferencia por USB

1. Conecta tu Moto G a una computadora con cable USB
2. Copia el archivo `AXONSHIELD_PyDroid3.py` a la carpeta de tu dispositivo
3. Desconecta el cable

---

## 🔧 Paso 3: Importar el Archivo en PyDroid 3

1. Abre **PyDroid 3**
2. Toca el botón **"+"** (crear nuevo archivo)
3. Selecciona **"Abrir archivo existente"**
4. Navega a la carpeta donde guardaste `AXONSHIELD_PyDroid3.py`
5. Selecciona el archivo
6. El código se abrirá en el editor

---

## ▶️ Paso 4: Ejecutar la Aplicación

### Primera ejecución:

1. Con el archivo abierto en PyDroid 3, toca el botón **"▶ Run"** (triángulo verde)
2. La app se ejecutará en la terminal integrada
3. Verás el menú principal de AXONSHIELD

### Ejecuciones posteriores:

1. Abre PyDroid 3
2. Selecciona el archivo `AXONSHIELD_PyDroid3.py` de tu lista de proyectos
3. Toca **"▶ Run"**

---

## 📋 Menú Principal

Cuando ejecutes la app, verás:

```
------------------------------------------------------------
AXONSHIELD v1.1 - PyDroid 3 Edition
Primeros Auxilios y Seguridad
------------------------------------------------------------
Desarrollador: Angel Antonio Carmona Garcia (Fundador)
Email: ac7280220@gmail.com
Marca: AXON
------------------------------------------------------------
1. Registrarse
2. Iniciar sesion
3. Salir
------------------------------------------------------------
```

---

## 👤 Paso 5: Crear tu Cuenta

### Registrarse como Usuario Normal:

1. Selecciona **opción 1** (Registrarse)
2. Ingresa:
   - **Nombre completo:** Tu nombre
   - **Email:** Tu correo (ej: usuario@gmail.com)
   - **Contraseña:** Una contraseña segura
3. Presiona Enter
4. Verás: "Usuario registrado exitosamente"

### Registrarse como Administrador (Fundador):

1. Selecciona **opción 1** (Registrarse)
2. Ingresa:
   - **Nombre completo:** Tu nombre
   - **Email:** `ac7280220@gmail.com` (email del fundador)
   - **Contraseña:** Una contraseña
3. Presiona Enter
4. Tu cuenta tendrá acceso al **Panel de Administrador**

---

## 🔐 Paso 6: Iniciar Sesión

1. En el menú principal, selecciona **opción 2** (Iniciar sesión)
2. Ingresa:
   - **Email:** El email que usaste al registrarte
   - **Contraseña:** Tu contraseña
3. Presiona Enter
4. Verás: "Login exitoso"

---

## 📚 Menú de Usuario

Después de iniciar sesión, verás:

```
------------------------------------------------------------
MENU - [Tu Nombre]
Version: FREE
------------------------------------------------------------
1. Ver primeros auxilios
2. Actualizar suscripcion
3. Mi perfil
4. Cerrar sesion
------------------------------------------------------------
```

### Opción 1: Ver Primeros Auxilios

- Muestra todos los primeros auxilios disponibles para tu versión
- **Versión FREE:** Acceso a procedimientos básicos (RCP, Heimlich, etc.)
- **Versión VIP:** Acceso a procedimientos avanzados (Fracturas, Shock, etc.)
- **Versión GOLDEN:** Acceso a todos los procedimientos

Selecciona un número para ver los pasos detallados.

### Opción 2: Actualizar Suscripción

Cambia tu plan:
- **FREE:** $0.00/mes (básico)
- **VIP:** $9.99/mes (avanzado)
- **GOLDEN:** $29.99/mes (completo)

Para planes pagos, elige método:
1. PayPal
2. Tarjeta de crédito

### Opción 3: Mi Perfil

Ver tu información:
- Nombre
- Email
- Versión actual

### Opción 4: Cerrar Sesión

Cierra tu sesión y vuelve al menú principal.

---

## 🛡️ Panel de Administrador (Solo Fundador)

Si iniciaste sesión con `ac7280220@gmail.com`, verás una opción adicional:

```
4. Panel de administrador
5. Cerrar sesion
```

### Funciones del Panel:

1. **Ver usuarios registrados**
   - Lista de todos los usuarios
   - Email, versión, fecha de registro

2. **Ver suscripciones activas**
   - Usuarios con suscripciones activas
   - Planes, precios, fechas

3. **Ver pagos**
   - Historial de transacciones
   - Total recaudado

4. **Estadísticas**
   - Total de usuarios
   - Suscripciones activas
   - Ingresos totales

5. **Configuración**
   - Cambiar precios de VIP y GOLDEN
   - Configurar email de PayPal

---

## 💾 Almacenamiento de Datos

La base de datos se guarda automáticamente en:
- **Ruta:** `axonshield_app.db`
- **Ubicación:** Carpeta de inicio de PyDroid 3
- **Datos guardados:**
  - Usuarios y contraseñas (hasheadas)
  - Suscripciones
  - Pagos
  - Configuración

---

## 🔄 Hacer Copia de Seguridad

Para respaldar tus datos:

1. Abre el **Administrador de Archivos** de tu Moto G
2. Navega a la carpeta de PyDroid 3
3. Busca el archivo `axonshield_app.db`
4. Cópialo a una ubicación segura (Google Drive, OneDrive, etc.)

---

## ⚠️ Solución de Problemas

### Problema: "ModuleNotFoundError: No module named 'sqlite3'"

**Solución:**
1. En PyDroid 3, ve a **Settings** (⚙️)
2. Busca **"Pip"** o **"Packages"**
3. Instala `sqlite3` si no está disponible

### Problema: "Permission denied" al guardar datos

**Solución:**
1. Abre PyDroid 3
2. Ve a **Settings** → **Permissions**
3. Habilita **"Storage"** o **"Files"**

### Problema: La app se cierra al ejecutar

**Solución:**
1. Verifica que el archivo no tenga errores de sintaxis
2. Intenta abrir el archivo nuevamente
3. Revisa la terminal para mensajes de error

### Problema: No puedo encontrar el archivo descargado

**Solución:**
1. En PyDroid 3, toca el botón **"+"**
2. Selecciona **"Abrir archivo existente"**
3. Navega a **"/storage/emulated/0/Download/"** (carpeta de descargas)

---

## 📞 Contacto y Soporte

- **Desarrollador:** Ángel Antonio Carmona García
- **Email:** ac7280220@gmail.com
- **Marca:** AXON
- **Versión:** 1.1
- **Plataforma:** PyDroid 3 en Android

---

## 🎯 Próximos Pasos

1. ✅ Instala PyDroid 3
2. ✅ Descarga `AXONSHIELD_PyDroid3.py`
3. ✅ Importa el archivo en PyDroid 3
4. ✅ Ejecuta la aplicación
5. ✅ Crea tu cuenta
6. ✅ Explora los primeros auxilios
7. ✅ Actualiza tu suscripción si lo deseas
8. ✅ Accede al panel de administrador (si eres el fundador)

---

## 📝 Notas Importantes

- La aplicación es **completamente funcional** en PyDroid 3
- Todos los datos se guardan **localmente** en tu dispositivo
- No requiere conexión a internet después de la instalación
- Puedes usar la app **sin conexión**
- Los datos son **privados** y no se comparten

---

**¡Disfruta de AXONSHIELD v1.1!**

*Desarrollado por Ángel Antonio Carmona García - Fundador y Dueño de AXON*
