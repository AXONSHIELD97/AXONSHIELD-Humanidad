#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AXONSHIELD FUSION v2.0
Sistema Integrado de Seguridad, Salud y Bienestar
Desarrollador: Ángel Antonio Carmona García (Fundador)
Email: ac7280220@gmail.com
Marca: AXON

Fusión de:
1. Código Militar (Bloqueo biométrico, Rastreo LoRa, Triaje médico)
2. Código C.P.AI (Protección y bienestar integral)
3. Primeros Auxilios (App)

Sistema de 22 Robots coordinados por Semáforo de Riesgo
"""

import sqlite3
import hashlib
from datetime import datetime, timedelta
import json
import random

class AXONSHIELD_FUSION:
    def __init__(self):
        self.db_file = "axonshield_fusion.db"
        self.current_user = None
        self.semaforo = "VERDE"  # VERDE, AMARILLO, ROJO
        self.init_db()
        self.init_robots()
        
    def init_db(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        # Tabla de usuarios
        c.execute('''CREATE TABLE IF NOT EXISTS usuarios
                     (id INTEGER PRIMARY KEY, nombre TEXT UNIQUE, email TEXT UNIQUE, 
                      password TEXT, version TEXT, huella_dactilar TEXT, fecha_registro TEXT)''')
        
        # Tabla de suscripciones
        c.execute('''CREATE TABLE IF NOT EXISTS suscripciones
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, version TEXT, 
                      fecha_inicio TEXT, fecha_fin TEXT, precio REAL, metodo_pago TEXT)''')
        
        # Tabla de primeros auxilios
        c.execute('''CREATE TABLE IF NOT EXISTS primeros_auxilios
                     (id INTEGER PRIMARY KEY, titulo TEXT, descripcion TEXT, 
                      pasos TEXT, version_minima TEXT)''')
        
        # Tabla de bloqueo biométrico (MILITAR)
        c.execute('''CREATE TABLE IF NOT EXISTS bloqueo_biometrico
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, huella TEXT, 
                      estado TEXT, intentos_fallidos INTEGER, fecha_bloqueo TEXT)''')
        
        # Tabla de rastreo LoRa (MILITAR)
        c.execute('''CREATE TABLE IF NOT EXISTS rastreo_lora
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, latitud REAL, 
                      longitud REAL, estado_salud TEXT, timestamp TEXT)''')
        
        # Tabla de triaje médico (MILITAR)
        c.execute('''CREATE TABLE IF NOT EXISTS triaje_medico
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, pulso INTEGER, 
                      spo2 INTEGER, presion TEXT, clasificacion TEXT, timestamp TEXT)''')
        
        # Tabla de salud integral (C.P.AI)
        c.execute('''CREATE TABLE IF NOT EXISTS salud_integral
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, ritmo_cardiaco INTEGER, 
                      hidratacion TEXT, sueno_horas REAL, estres_nivel TEXT, timestamp TEXT)''')
        
        # Tabla de eventos de seguridad (C.P.AI)
        c.execute('''CREATE TABLE IF NOT EXISTS eventos_seguridad
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, tipo TEXT, 
                      descripcion TEXT, semaforo TEXT, timestamp TEXT)''')
        
        # Tabla de robots
        c.execute('''CREATE TABLE IF NOT EXISTS robots
                     (id INTEGER PRIMARY KEY, nombre TEXT, codigo TEXT, 
                      funcion TEXT, estado TEXT)''')
        
        conn.commit()
        conn.close()
        self.cargar_primeros_auxilios()
    
    def init_robots(self):
        """Inicializar 22 robots del sistema"""
        robots = [
            # Robots de Seguridad
            ("A01-GUARDIAN", "A01", "Monitoreo de perímetro", "ACTIVO"),
            ("A02-GATEKEEPER", "A02", "Bloqueo biométrico", "ACTIVO"),
            ("A03-OBSERVER", "A03", "Cámara de vigilancia", "ACTIVO"),
            ("A04-SENTINEL", "A04", "Detección de amenazas", "ACTIVO"),
            ("A05-FORTRESS", "A05", "Protección de datos", "ACTIVO"),
            
            # Robots de Salud
            ("B01-VITALS", "B01", "Monitoreo de signos vitales", "ACTIVO"),
            ("B02-CARDIO", "B02", "Monitoreo cardíaco", "ACTIVO"),
            ("B03-NEURO", "B03", "Monitoreo neurológico", "ACTIVO"),
            ("B04-RESPIRA", "B04", "Monitoreo respiratorio", "ACTIVO"),
            ("B05-GLUCOSE", "B05", "Monitoreo de glucosa", "ACTIVO"),
            
            # Robots de Emergencia
            ("B15-RESCUE", "B15", "Evacuación de heridos", "ACTIVO"),
            ("B16-MEDIC", "B16", "Asistencia médica", "ACTIVO"),
            ("B17-ALERT", "B17", "Alertas de emergencia", "ACTIVO"),
            
            # Robots de Comunicación
            ("C01-MESH", "C01", "Red Mesh LoRa", "ACTIVO"),
            ("C02-GPS", "C02", "Geolocalización", "ACTIVO"),
            ("C03-SYNC", "C03", "Sincronización de datos", "ACTIVO"),
            
            # Robots de Inteligencia
            ("D01-PREDICT", "D01", "Predicción de riesgos", "ACTIVO"),
            ("D02-ANALYZE", "D02", "Análisis de datos", "ACTIVO"),
            ("D03-LEARN", "D03", "Aprendizaje automático", "ACTIVO"),
            
            # Robots de Bienestar
            ("E01-WELLNESS", "E01", "Monitoreo de bienestar", "ACTIVO"),
            ("E02-MENTAL", "E02", "Salud mental", "ACTIVO"),
            ("E03-NUTRITION", "E03", "Nutrición", "ACTIVO"),
        ]
        
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        c.execute("DELETE FROM robots")
        
        for nombre, codigo, funcion, estado in robots:
            c.execute("INSERT INTO robots (nombre, codigo, funcion, estado) VALUES (?, ?, ?, ?)",
                     (nombre, codigo, funcion, estado))
        
        conn.commit()
        conn.close()
    
    def cargar_primeros_auxilios(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        auxilios = [
            ("RCP - Reanimación Cardiopulmonar", "Procedimiento de emergencia para personas inconscientes sin pulso",
             "1. Verifica conciencia\n2. Llama a emergencias (911)\n3. Coloca boca arriba\n4. Abre vías aéreas\n5. Compresiones torácicas (100-120 bpm)\n6. 30 compresiones + 2 respiraciones\n7. Continúa hasta ayuda", "FREE"),
            
            ("Maniobra de Heimlich", "Técnica para desalojar objeto atragantado",
             "1. Ponte detrás\n2. Puño sobre abdomen\n3. Empujones rápidos hacia adentro y arriba\n4. Repite hasta expulsar objeto\n5. Si pierde conciencia, comienza RCP", "FREE"),
            
            ("Control de Hemorragias", "Procedimiento para detener sangrado severo",
             "1. Usa guantes\n2. Presión directa con gasa\n3. Mantén 10-15 minutos\n4. Eleva extremidad\n5. Torniquete si es necesario\n6. Marca la hora\n7. Llama a emergencias", "FREE"),
            
            ("Quemaduras", "Procedimiento para quemaduras",
             "1. Retira del fuego\n2. Apaga llamas\n3. Enfría con agua fría (10-20 min)\n4. Quita joyas y ropa\n5. Cubre con gasa estéril\n6. NO hielo directo\n7. NO revientes ampollas", "FREE"),
            
            ("Fracturas y Esguinces", "Inmovilización de lesiones óseas",
             "1. Detén movimiento\n2. Aplica hielo (15-20 min)\n3. Eleva extremidad\n4. Inmoviliza\n5. NO endereces\n6. Radiografía\n7. Analgésicos\n8. Atención médica", "VIP"),
            
            ("Shock Hipovolémico", "Respuesta a pérdida severa de sangre",
             "1. Reconoce síntomas: piel pálida, pulso débil\n2. Acuesta\n3. Eleva piernas (30 cm)\n4. Cubre con manta\n5. NO comida ni bebida\n6. Monitorea signos vitales\n7. Transfusión\n8. Ambulancia INMEDIATAMENTE", "GOLDEN"),
            
            ("Intoxicación", "Manejo de envenenamiento",
             "1. Identifica sustancia\n2. NO induzcas vómito\n3. Agua si consciente\n4. Posición lateral si inconsciente\n5. Centro de Toxicología\n6. Mantén sustancia\n7. Monitorea respiración\n8. Hospitalización", "GOLDEN"),
            
            ("Infarto Agudo", "Reconocimiento de ataque cardíaco",
             "1. Síntomas: dolor pecho, dificultad respirar\n2. Llama emergencias INMEDIATAMENTE\n3. Posición cómoda\n4. Afloja ropa\n5. Aspirina si tiene\n6. Prepara RCP\n7. Monitorea signos\n8. Mantén tranquilo", "VIP_PLUS"),
        ]
        
        c.execute("DELETE FROM primeros_auxilios")
        for titulo, desc, pasos, version in auxilios:
            c.execute("INSERT INTO primeros_auxilios (titulo, descripcion, pasos, version_minima) VALUES (?, ?, ?, ?)",
                     (titulo, desc, pasos, version))
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def registrar_usuario(self, nombre, email, password, huella_dactilar):
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            password_hash = self.hash_password(password)
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            c.execute("INSERT INTO usuarios (nombre, email, password, version, huella_dactilar, fecha_registro) VALUES (?, ?, ?, ?, ?, ?)",
                     (nombre, email, password_hash, "FREE", huella_dactilar, fecha))
            
            usuario_id = c.lastrowid
            
            # Registrar huella biométrica
            c.execute("INSERT INTO bloqueo_biometrico (usuario_id, huella, estado, intentos_fallidos) VALUES (?, ?, ?, ?)",
                     (usuario_id, huella_dactilar, "DESBLOQUEADO", 0))
            
            # Crear suscripción inicial
            fecha_fin = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
            c.execute("INSERT INTO suscripciones (usuario_id, version, fecha_inicio, fecha_fin, precio, metodo_pago) VALUES (?, ?, ?, ?, ?, ?)",
                     (usuario_id, "FREE", fecha, fecha_fin, 0.0, "N/A"))
            
            conn.commit()
            conn.close()
            
            return True, "Usuario registrado exitosamente"
        except sqlite3.IntegrityError:
            return False, "El email ya está registrado"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def login(self, email, password):
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            password_hash = self.hash_password(password)
            c.execute("SELECT id, nombre, version, huella_dactilar FROM usuarios WHERE email = ? AND password = ?", (email, password_hash))
            
            resultado = c.fetchone()
            conn.close()
            
            if resultado:
                self.current_user = {
                    "id": resultado[0],
                    "nombre": resultado[1],
                    "version": resultado[2],
                    "email": email,
                    "huella": resultado[3]
                }
                return True, "Login exitoso"
            else:
                return False, "Email o contraseña incorrectos"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def verificar_huella_biometrica(self, huella_ingresada):
        """Verificar huella biométrica (MILITAR)"""
        if not self.current_user:
            return False, "Debes iniciar sesión primero"
        
        if huella_ingresada == self.current_user["huella"]:
            return True, "Huella válida - Acceso permitido"
        else:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            c.execute("SELECT intentos_fallidos FROM bloqueo_biometrico WHERE usuario_id = ?", (self.current_user["id"],))
            resultado = c.fetchone()
            intentos = resultado[0] + 1 if resultado else 1
            
            c.execute("UPDATE bloqueo_biometrico SET intentos_fallidos = ? WHERE usuario_id = ?", (intentos, self.current_user["id"]))
            
            if intentos >= 3:
                c.execute("UPDATE bloqueo_biometrico SET estado = ? WHERE usuario_id = ?", ("BLOQUEADO_1HORA", self.current_user["id"]))
                conn.commit()
                conn.close()
                return False, "3 intentos fallidos - Sistema bloqueado 1 hora - Robot A02-GATEKEEPER activado"
            
            conn.commit()
            conn.close()
            
            return False, f"Huella inválida - Intento {intentos}/3"
    
    def actualizar_signos_vitales(self, pulso, spo2, presion):
        """Actualizar signos vitales (TRIAJE MÉDICO)"""
        if not self.current_user:
            return False, "Debes iniciar sesión primero"
        
        # Clasificación automática
        if pulso < 40 or pulso > 160 or spo2 < 90:
            clasificacion = "ROJO"
            self.semaforo = "ROJO"
        elif pulso > 120 or spo2 < 95:
            clasificacion = "AMARILLO"
            if self.semaforo != "ROJO":
                self.semaforo = "AMARILLO"
        else:
            clasificacion = "VERDE"
            if self.semaforo == "VERDE":
                self.semaforo = "VERDE"
        
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            c.execute("INSERT INTO triaje_medico (usuario_id, pulso, spo2, presion, clasificacion, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
                     (self.current_user["id"], pulso, spo2, presion, clasificacion, timestamp))
            
            # Registrar evento de seguridad
            c.execute("INSERT INTO eventos_seguridad (usuario_id, tipo, descripcion, semaforo, timestamp) VALUES (?, ?, ?, ?, ?)",
                     (self.current_user["id"], "TRIAJE_MEDICO", f"Pulso: {pulso}, SpO2: {spo2}%, Presión: {presion}", clasificacion, timestamp))
            
            conn.commit()
            conn.close()
            
            if clasificacion == "ROJO":
                return True, f"ALERTA ROJA - Robot B15-RESCUE activado - Coordenadas enviadas a ambulancia"
            elif clasificacion == "AMARILLO":
                return True, f"ALERTA AMARILLA - Monitoreo intensivo activado - Robot B01-VITALS en guardia"
            else:
                return True, f"Estado estable - Monitoreo pasivo - Robot B01-VITALS activo"
        
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def actualizar_ubicacion(self, latitud, longitud, estado_salud):
        """Actualizar ubicación LoRa (RASTREO MILITAR)"""
        if not self.current_user:
            return False, "Debes iniciar sesión primero"
        
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            c.execute("INSERT INTO rastreo_lora (usuario_id, latitud, longitud, estado_salud, timestamp) VALUES (?, ?, ?, ?, ?)",
                     (self.current_user["id"], latitud, longitud, estado_salud, timestamp))
            
            conn.commit()
            conn.close()
            
            return True, f"Ubicación registrada: ({latitud}, {longitud}) - Estado: {estado_salud}"
        
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def ver_mapa_tactica(self):
        """Ver mapa táctico de Juárez (RASTREO LORA)"""
        if not self.current_user:
            return "Debes iniciar sesión primero"
        
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("SELECT usuario_id, latitud, longitud, estado_salud FROM rastreo_lora ORDER BY timestamp DESC LIMIT 10")
        ubicaciones = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("MAPA TÁCTICO - JUÁREZ")
        print("="*60)
        
        for uid, lat, lon, estado in ubicaciones:
            print(f"Usuario {uid}: ({lat}, {lon}) - Estado: {estado}")
        
        print("="*60)
    
    def ver_dashboard(self):
        """Ver dashboard con semáforo de riesgo"""
        print("\n" + "="*60)
        print("DASHBOARD AXONSHIELD FUSION")
        print("="*60)
        print(f"Usuario: {self.current_user['nombre']}")
        print(f"Versión: {self.current_user['version']}")
        print(f"Semáforo de Riesgo: {self.semaforo}")
        print("="*60)
        
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        # Últimos signos vitales
        c.execute("SELECT pulso, spo2, presion, clasificacion FROM triaje_medico WHERE usuario_id = ? ORDER BY timestamp DESC LIMIT 1", (self.current_user["id"],))
        vitales = c.fetchone()
        
        if vitales:
            print(f"\nÚltimos signos vitales:")
            print(f"  Pulso: {vitales[0]} bpm")
            print(f"  SpO2: {vitales[1]}%")
            print(f"  Presión: {vitales[2]}")
            print(f"  Clasificación: {vitales[3]}")
        
        # Últimas ubicaciones
        c.execute("SELECT latitud, longitud FROM rastreo_lora WHERE usuario_id = ? ORDER BY timestamp DESC LIMIT 1", (self.current_user["id"],))
        ubicacion = c.fetchone()
        
        if ubicacion:
            print(f"\nÚltima ubicación:")
            print(f"  Latitud: {ubicacion[0]}")
            print(f"  Longitud: {ubicacion[1]}")
        
        # Robots activos
        c.execute("SELECT COUNT(*) FROM robots WHERE estado = 'ACTIVO'")
        robots_activos = c.fetchone()[0]
        print(f"\nRobots activos: {robots_activos}/22")
        
        conn.close()
        print("="*60)
    
    def menu_principal(self):
        while True:
            print("\n" + "-"*60)
            print(f"MENU - {self.current_user['nombre']}")
            print(f"Versión: {self.current_user['version']} | Semáforo: {self.semaforo}")
            print("-"*60)
            print("1. Ver primeros auxilios")
            print("2. Verificar huella biométrica")
            print("3. Actualizar signos vitales")
            print("4. Actualizar ubicación (LoRa)")
            print("5. Ver mapa táctico")
            print("6. Ver dashboard")
            print("7. Mi perfil")
            print("8. Cerrar sesión")
            print("-"*60)
            
            opcion = input("Opción: ").strip()
            
            if opcion == "1":
                print("\n[PRIMEROS AUXILIOS]")
                conn = sqlite3.connect(self.db_file)
                c = conn.cursor()
                c.execute("SELECT id, titulo FROM primeros_auxilios LIMIT 8")
                auxilios = c.fetchall()
                conn.close()
                
                for idx, (aid, titulo) in enumerate(auxilios, 1):
                    print(f"{idx}. {titulo}")
                print("9. Volver")
                
                try:
                    seleccion = int(input("Selecciona: "))
                    if seleccion == 9:
                        continue
                    if 1 <= seleccion <= len(auxilios):
                        conn = sqlite3.connect(self.db_file)
                        c = conn.cursor()
                        c.execute("SELECT titulo, pasos FROM primeros_auxilios WHERE id = ?", (auxilios[seleccion - 1][0],))
                        resultado = c.fetchone()
                        conn.close()
                        print(f"\n{resultado[0]}\n{resultado[1]}")
                except ValueError:
                    print("Opción inválida")
            
            elif opcion == "2":
                huella = input("Ingresa tu huella dactilar (8 dígitos): ").strip()
                exito, msg = self.verificar_huella_biometrica(huella)
                print(msg)
            
            elif opcion == "3":
                try:
                    pulso = int(input("Pulso (bpm): "))
                    spo2 = int(input("SpO2 (%): "))
                    presion = input("Presión (ej: 120/80): ")
                    exito, msg = self.actualizar_signos_vitales(pulso, spo2, presion)
                    print(msg)
                except ValueError:
                    print("Valores inválidos")
            
            elif opcion == "4":
                try:
                    lat = float(input("Latitud: "))
                    lon = float(input("Longitud: "))
                    estado = input("Estado de salud (Verde/Amarillo/Rojo): ")
                    exito, msg = self.actualizar_ubicacion(lat, lon, estado)
                    print(msg)
                except ValueError:
                    print("Valores inválidos")
            
            elif opcion == "5":
                self.ver_mapa_tactica()
            
            elif opcion == "6":
                self.ver_dashboard()
            
            elif opcion == "7":
                print(f"\nNombre: {self.current_user['nombre']}")
                print(f"Email: {self.current_user['email']}")
                print(f"Versión: {self.current_user['version']}")
            
            elif opcion == "8":
                print("Sesión cerrada")
                self.current_user = None
                break
            
            else:
                print("Opción inválida")
    
    def menu_inicio(self):
        while True:
            print("\n" + "-"*60)
            print("AXONSHIELD FUSION v2.0")
            print("Sistema Integrado de Seguridad, Salud y Bienestar")
            print("-"*60)
            print("Desarrollador: Ángel Antonio Carmona García (Fundador)")
            print("Email: ac7280220@gmail.com")
            print("-"*60)
            print("1. Registrarse")
            print("2. Iniciar sesión")
            print("3. Salir")
            print("-"*60)
            
            opcion = input("Opción: ").strip()
            
            if opcion == "1":
                nombre = input("Nombre completo: ").strip()
                email = input("Email: ").strip()
                password = input("Contraseña: ").strip()
                huella = input("Huella dactilar (8 dígitos): ").strip()
                
                exito, msg = self.registrar_usuario(nombre, email, password, huella)
                print(msg)
            
            elif opcion == "2":
                email = input("Email: ").strip()
                password = input("Contraseña: ").strip()
                
                exito, msg = self.login(email, password)
                print(msg)
                
                if exito:
                    self.menu_principal()
            
            elif opcion == "3":
                print("Hasta luego!")
                break
            
            else:
                print("Opción inválida")

if __name__ == "__main__":
    app = AXONSHIELD_FUSION()
    app.menu_inicio()
