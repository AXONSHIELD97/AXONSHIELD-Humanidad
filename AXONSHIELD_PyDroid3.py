#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AXONSHIELD v1.1 - PYDROID 3 EDITION
Desarrollador: Angel Antonio Carmona Garcia (Fundador y Dueno)
Email: ac7280220@gmail.com
Marca: AXON
Aplicacion de Primeros Auxilios y Seguridad
PANEL DE USUARIO + PANEL DE ADMINISTRADOR

Optimizado para PyDroid 3 en Android
"""

import sqlite3
import hashlib
from datetime import datetime, timedelta
import json
import os
import sys

class AXONSHIELD_APP:
    def __init__(self):
        # Detectar ruta de almacenamiento en PyDroid 3
        if os.path.exists('/data/data/com.termux/files/home'):
            self.db_path = '/data/data/com.termux/files/home'
        elif os.path.exists(os.path.expanduser('~')):
            self.db_path = os.path.expanduser('~')
        else:
            self.db_path = '.'
        
        self.db_file = os.path.join(self.db_path, "axonshield_app.db")
        self.current_user = None
        self.is_admin = False
        self.init_db()
        
    def init_db(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        # Tabla de usuarios
        c.execute('''CREATE TABLE IF NOT EXISTS usuarios
                     (id INTEGER PRIMARY KEY, nombre TEXT UNIQUE, email TEXT UNIQUE, 
                      password TEXT, version TEXT, es_admin INTEGER, fecha_registro TEXT)''')
        
        # Tabla de suscripciones
        c.execute('''CREATE TABLE IF NOT EXISTS suscripciones
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, version TEXT, 
                      fecha_inicio TEXT, fecha_fin TEXT, precio REAL, metodo_pago TEXT, estado TEXT)''')
        
        # Tabla de primeros auxilios
        c.execute('''CREATE TABLE IF NOT EXISTS primeros_auxilios
                     (id INTEGER PRIMARY KEY, titulo TEXT, descripcion TEXT, 
                      pasos TEXT, version_minima TEXT)''')
        
        # Tabla de pagos
        c.execute('''CREATE TABLE IF NOT EXISTS pagos
                     (id INTEGER PRIMARY KEY, usuario_id INTEGER, monto REAL, 
                      metodo TEXT, estado TEXT, fecha TEXT, transaccion_id TEXT)''')
        
        # Tabla de configuracion
        c.execute('''CREATE TABLE IF NOT EXISTS configuracion
                     (id INTEGER PRIMARY KEY, clave TEXT UNIQUE, valor TEXT)''')
        
        conn.commit()
        conn.close()
        
        self.cargar_primeros_auxilios()
        self.cargar_configuracion()
    
    def cargar_configuracion(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        configuraciones = [
            ("NOMBRE_EMPRESA", "AXONSHIELD by AXON"),
            ("FUNDADOR", "Angel Antonio Carmona Garcia"),
            ("EMAIL_FUNDADOR", "ac7280220@gmail.com"),
            ("PRECIO_VIP", "9.99"),
            ("PRECIO_GOLDEN", "29.99"),
            ("MONEDA", "USD"),
            ("PAYPAL_EMAIL", ""),
        ]
        
        for clave, valor in configuraciones:
            c.execute("SELECT * FROM configuracion WHERE clave = ?", (clave,))
            if not c.fetchone():
                c.execute("INSERT INTO configuracion (clave, valor) VALUES (?, ?)", (clave, valor))
        
        conn.commit()
        conn.close()
    
    def cargar_primeros_auxilios(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        # Verificar si ya existen datos
        c.execute("SELECT COUNT(*) FROM primeros_auxilios")
        if c.fetchone()[0] > 0:
            conn.close()
            return
        
        auxilios = [
            ("RCP - Reanimacion Cardiopulmonar", "Procedimiento de emergencia para personas inconscientes sin pulso",
             "1. Verifica conciencia (toca y grita)\n2. Llama a emergencias (911)\n3. Coloca a la persona boca arriba\n4. Abre las vias aereas (inclina cabeza)\n5. Comienza compresiones toracicas (100-120 bpm)\n6. Realiza 30 compresiones\n7. Proporciona 2 respiraciones de rescate\n8. Continua hasta que llegue ayuda", "FREE"),
            
            ("Maniobra de Heimlich", "Tecnica para desalojar objeto atragantado",
             "1. Ponte detras de la persona\n2. Coloca puno sobre el abdomen (entre ombligo y costillas)\n3. Agarra puno con otra mano\n4. Realiza empujones rapidos hacia adentro y arriba\n5. Repite hasta que expulse el objeto\n6. Si pierde conciencia, comienza RCP", "FREE"),
            
            ("Control de Hemorragias", "Procedimiento para detener sangrado severo",
             "1. Usa guantes si es posible\n2. Aplica presion directa con gasa limpia\n3. Mantén presion durante 10-15 minutos\n4. Si sangra a través, añade más gasa (no remuevas)\n5. Eleva la extremidad por encima del corazon\n6. Aplica torniquete si es necesario (muslo/brazo)\n7. Marca la hora en el torniquete\n8. Llama a emergencias", "FREE"),
            
            ("Quemaduras", "Procedimiento para quemaduras de diferentes grados",
             "1. Retira a la persona del fuego\n2. Apaga las llamas (cubre con manta)\n3. Enfria con agua fria (10-20 minutos)\n4. Quita joyas y ropa (si no está pegada)\n5. Cubre con gasa esteril (no adhesiva)\n6. NO apliques hielo directamente\n7. NO revientes ampollas\n8. Llama a emergencias si es severa", "FREE"),
            
            ("Fracturas y Esguinces", "Inmovilizacion y cuidado de lesiones oseas",
             "1. Detén el movimiento de la extremidad\n2. Aplica hielo (15-20 minutos)\n3. Eleva la extremidad\n4. Inmoviliza con cabestrillo o vendaje\n5. NO intentes enderezar\n6. Toma radiografia para confirmar\n7. Usa analgesicos si es necesario\n8. Busca atencion medica", "VIP"),
            
            ("Shock Hipovolemica", "Respuesta a pérdida severa de sangre",
             "1. Reconoce sintomas: piel palida, pulso debil, confusion\n2. Acuesta a la persona\n3. Eleva las piernas (30 cm)\n4. Cubre con manta para mantener calor\n5. NO le des comida ni bebida\n6. Monitorea signos vitales\n7. Prepara para transfusion\n8. Llama a ambulancia INMEDIATAMENTE", "GOLDEN"),
            
            ("Intoxicacion", "Manejo de envenenamiento por sustancias",
             "1. Identifica la sustancia si es posible\n2. NO induzcas vomito\n3. Si está consciente, dale agua\n4. Si está inconsciente, coloca en posicion lateral\n5. Llama a Centro de Toxicologia\n6. Mantén la sustancia para análisis\n7. Monitorea respiracion\n8. Prepara para hospitalizacion", "GOLDEN"),
            
            ("Infarto Agudo", "Reconocimiento y respuesta a ataque cardiaco",
             "1. Reconoce sintomas: dolor pecho, dificultad respirar, sudoracion\n2. Llama a emergencias INMEDIATAMENTE\n3. Sienta a la persona en posicion comoda\n4. Afloja ropa apretada\n5. Si tiene aspirina, dale una\n6. Prepara RCP si es necesario\n7. Monitorea signos vitales\n8. Mantén a la persona tranquila", "VIP_PLUS"),
        ]
        
        for titulo, desc, pasos, version in auxilios:
            c.execute("INSERT INTO primeros_auxilios (titulo, descripcion, pasos, version_minima) VALUES (?, ?, ?, ?)",
                     (titulo, desc, pasos, version))
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def registrar_usuario(self, nombre, email, password, es_admin=False):
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            password_hash = self.hash_password(password)
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            c.execute("INSERT INTO usuarios (nombre, email, password, version, es_admin, fecha_registro) VALUES (?, ?, ?, ?, ?, ?)",
                     (nombre, email, password_hash, "FREE", 1 if es_admin else 0, fecha))
            
            usuario_id = c.lastrowid
            
            fecha_fin = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
            c.execute("INSERT INTO suscripciones (usuario_id, version, fecha_inicio, fecha_fin, precio, metodo_pago, estado) VALUES (?, ?, ?, ?, ?, ?, ?)",
                     (usuario_id, "FREE", fecha, fecha_fin, 0.0, "N/A", "ACTIVA"))
            
            conn.commit()
            conn.close()
            
            return True, "Usuario registrado exitosamente"
        except sqlite3.IntegrityError:
            return False, "El email ya esta registrado"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def login(self, email, password):
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            password_hash = self.hash_password(password)
            c.execute("SELECT id, nombre, version, es_admin FROM usuarios WHERE email = ? AND password = ?", (email, password_hash))
            
            resultado = c.fetchone()
            conn.close()
            
            if resultado:
                self.current_user = {
                    "id": resultado[0],
                    "nombre": resultado[1],
                    "version": resultado[2],
                    "email": email
                }
                self.is_admin = bool(resultado[3])
                return True, "Login exitoso"
            else:
                return False, "Email o contraseña incorrectos"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def ver_primeros_auxilios(self):
        if not self.current_user:
            return "Debes iniciar sesion primero"
        
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        version_actual = self.current_user["version"]
        versiones_permitidas = ["FREE"]
        
        if version_actual in ["VIP", "GOLDEN", "VIP_PLUS"]:
            versiones_permitidas.append("VIP")
        if version_actual in ["GOLDEN", "VIP_PLUS"]:
            versiones_permitidas.append("GOLDEN")
        if version_actual == "VIP_PLUS":
            versiones_permitidas.append("VIP_PLUS")
        
        c.execute("SELECT id, titulo, version_minima FROM primeros_auxilios WHERE version_minima IN ({})".format(
            ','.join('?' * len(versiones_permitidas))), versiones_permitidas)
        
        auxilios = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("[PRIMEROS AUXILIOS]")
        print("="*60)
        
        for idx, (aid, titulo, version) in enumerate(auxilios, 1):
            print(f"{idx}. {titulo} [{version}]")
        
        print(f"{len(auxilios) + 1}. Volver")
        
        return auxilios
    
    def ver_detalle_auxilio(self, auxilio_id):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("SELECT titulo, descripcion, pasos FROM primeros_auxilios WHERE id = ?", (auxilio_id,))
        resultado = c.fetchone()
        conn.close()
        
        if resultado:
            print("\n" + "="*60)
            print(resultado[0].upper())
            print("="*60)
            print(f"Descripcion: {resultado[1]}")
            print(f"\nPASOS:\n{resultado[2]}")
            print("="*60)
        
        return resultado
    
    def actualizar_suscripcion(self, nueva_version, metodo_pago):
        if not self.current_user:
            return False, "Debes iniciar sesion primero"
        
        try:
            conn = sqlite3.connect(self.db_file)
            c = conn.cursor()
            
            precios = {"FREE": 0.0, "VIP": 9.99, "GOLDEN": 29.99}
            precio = precios.get(nueva_version, 0.0)
            
            fecha_inicio = datetime.now().strftime("%Y-%m-%d")
            fecha_fin = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
            
            c.execute("UPDATE usuarios SET version = ? WHERE id = ?", (nueva_version, self.current_user["id"]))
            c.execute("INSERT INTO suscripciones (usuario_id, version, fecha_inicio, fecha_fin, precio, metodo_pago, estado) VALUES (?, ?, ?, ?, ?, ?, ?)",
                     (self.current_user["id"], nueva_version, fecha_inicio, fecha_fin, precio, metodo_pago, "ACTIVA"))
            
            if precio > 0:
                c.execute("INSERT INTO pagos (usuario_id, monto, metodo, estado, fecha, transaccion_id) VALUES (?, ?, ?, ?, ?, ?)",
                         (self.current_user["id"], precio, metodo_pago, "PENDIENTE", fecha_inicio, f"TXN_{self.current_user['id']}_{int(datetime.now().timestamp())}"))
            
            conn.commit()
            conn.close()
            
            self.current_user["version"] = nueva_version
            
            if precio > 0:
                return True, f"Suscripcion actualizada a {nueva_version} - Pago de ${precio} USD pendiente via {metodo_pago}"
            else:
                return True, f"Suscripcion actualizada a {nueva_version}"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def panel_admin(self):
        if not self.is_admin:
            print("No tienes permisos de administrador")
            return
        
        while True:
            print("\n" + "-"*60)
            print("PANEL DE ADMINISTRADOR - AXONSHIELD")
            print("Fundador: Angel Antonio Carmona Garcia")
            print("-"*60)
            print("1. Ver usuarios registrados")
            print("2. Ver suscripciones activas")
            print("3. Ver pagos")
            print("4. Estadisticas")
            print("5. Configuracion")
            print("6. Volver")
            print("-"*60)
            
            opcion = input("Opcion: ").strip()
            
            if opcion == "1":
                self.ver_usuarios_admin()
            elif opcion == "2":
                self.ver_suscripciones_admin()
            elif opcion == "3":
                self.ver_pagos_admin()
            elif opcion == "4":
                self.ver_estadisticas_admin()
            elif opcion == "5":
                self.configuracion_admin()
            elif opcion == "6":
                break
            else:
                print("Opcion invalida")
    
    def ver_usuarios_admin(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("SELECT id, nombre, email, version, fecha_registro FROM usuarios ORDER BY fecha_registro DESC")
        usuarios = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("USUARIOS REGISTRADOS")
        print("="*60)
        print(f"Total: {len(usuarios)}")
        print("="*60)
        
        for uid, nombre, email, version, fecha in usuarios:
            print(f"ID: {uid} | {nombre} | {email} | {version} | {fecha}")
        
        print("="*60)
    
    def ver_suscripciones_admin(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("""SELECT s.id, u.nombre, s.version, s.fecha_inicio, s.fecha_fin, s.precio, s.estado 
                     FROM suscripciones s 
                     JOIN usuarios u ON s.usuario_id = u.id 
                     WHERE s.estado = 'ACTIVA' 
                     ORDER BY s.fecha_inicio DESC""")
        suscripciones = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("SUSCRIPCIONES ACTIVAS")
        print("="*60)
        print(f"Total: {len(suscripciones)}")
        print("="*60)
        
        for sid, nombre, version, inicio, fin, precio, estado in suscripciones:
            print(f"ID: {sid} | {nombre} | {version} | ${precio} | {estado}")
            print(f"  {inicio} - {fin}")
        
        print("="*60)
    
    def ver_pagos_admin(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("""SELECT p.id, u.nombre, p.monto, p.metodo, p.estado, p.fecha 
                     FROM pagos p 
                     JOIN usuarios u ON p.usuario_id = u.id 
                     ORDER BY p.fecha DESC""")
        pagos = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("REGISTRO DE PAGOS")
        print("="*60)
        print(f"Total de transacciones: {len(pagos)}")
        
        total_recaudado = 0
        for pid, nombre, monto, metodo, estado, fecha in pagos:
            print(f"ID: {pid} | {nombre} | ${monto} | {metodo} | {estado} | {fecha}")
            if estado == "COMPLETADO":
                total_recaudado += monto
        
        print("="*60)
        print(f"Total recaudado: ${total_recaudado}")
        print("="*60)
    
    def ver_estadisticas_admin(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute("SELECT COUNT(*) FROM usuarios")
        total_usuarios = c.fetchone()[0]
        
        c.execute("SELECT version, COUNT(*) FROM usuarios GROUP BY version")
        usuarios_por_version = c.fetchall()
        
        c.execute("SELECT SUM(monto) FROM pagos WHERE estado = 'COMPLETADO'")
        ingresos = c.fetchone()[0] or 0
        
        c.execute("SELECT COUNT(*) FROM suscripciones WHERE estado = 'ACTIVA'")
        suscripciones_activas = c.fetchone()[0]
        
        conn.close()
        
        print("\n" + "="*60)
        print("ESTADISTICAS")
        print("="*60)
        print(f"Total de usuarios: {total_usuarios}")
        print(f"Suscripciones activas: {suscripciones_activas}")
        print(f"Ingresos totales: ${ingresos}")
        print("\nUsuarios por version:")
        for version, cantidad in usuarios_por_version:
            print(f"  {version}: {cantidad}")
        print("="*60)
    
    def configuracion_admin(self):
        print("\n" + "="*60)
        print("CONFIGURACION")
        print("="*60)
        print("1. Cambiar precio VIP")
        print("2. Cambiar precio GOLDEN")
        print("3. Configurar PayPal")
        print("4. Ver configuracion actual")
        print("5. Volver")
        print("="*60)
        
        opcion = input("Opcion: ").strip()
        
        if opcion == "1":
            nuevo_precio = input("Nuevo precio VIP (USD): ").strip()
            self.actualizar_configuracion("PRECIO_VIP", nuevo_precio)
            print(f"Precio VIP actualizado a ${nuevo_precio}")
        elif opcion == "2":
            nuevo_precio = input("Nuevo precio GOLDEN (USD): ").strip()
            self.actualizar_configuracion("PRECIO_GOLDEN", nuevo_precio)
            print(f"Precio GOLDEN actualizado a ${nuevo_precio}")
        elif opcion == "3":
            email_paypal = input("Email de PayPal: ").strip()
            self.actualizar_configuracion("PAYPAL_EMAIL", email_paypal)
            print(f"Email de PayPal configurado: {email_paypal}")
        elif opcion == "4":
            self.ver_configuracion()
    
    def actualizar_configuracion(self, clave, valor):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        c.execute("UPDATE configuracion SET valor = ? WHERE clave = ?", (valor, clave))
        conn.commit()
        conn.close()
    
    def ver_configuracion(self):
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        c.execute("SELECT clave, valor FROM configuracion")
        config = c.fetchall()
        conn.close()
        
        print("\n" + "="*60)
        print("CONFIGURACION ACTUAL")
        print("="*60)
        for clave, valor in config:
            print(f"{clave}: {valor}")
        print("="*60)
    
    def menu_usuario(self):
        while True:
            print("\n" + "-"*60)
            print(f"MENU - {self.current_user['nombre']}")
            print(f"Version: {self.current_user['version']}")
            print("-"*60)
            print("1. Ver primeros auxilios")
            print("2. Actualizar suscripcion")
            print("3. Mi perfil")
            if self.is_admin:
                print("4. Panel de administrador")
                print("5. Cerrar sesion")
            else:
                print("4. Cerrar sesion")
            print("-"*60)
            
            opcion = input("Opcion: ").strip()
            
            if opcion == "1":
                auxilios = self.ver_primeros_auxilios()
                if isinstance(auxilios, str):
                    print(auxilios)
                    continue
                
                try:
                    seleccion = int(input("Selecciona: "))
                    if seleccion == len(auxilios) + 1:
                        continue
                    if 1 <= seleccion <= len(auxilios):
                        self.ver_detalle_auxilio(auxilios[seleccion - 1][0])
                except ValueError:
                    print("Opcion invalida")
            
            elif opcion == "2":
                print("\n" + "="*60)
                print("VERSIONES Y PRECIOS (USD)")
                print("="*60)
                print("FREE")
                print("  Precio: $0.00")
                print("  Primeros auxilios basicos")
                print("\nVIP")
                print("  Precio: $9.99/mes")
                print("  Primeros auxilios avanzados")
                print("\nGOLDEN")
                print("  Precio: $29.99/mes")
                print("  Primeros auxilios + Monitoreo")
                print("="*60)
                
                nueva_version = input("Selecciona version (FREE/VIP/GOLDEN): ").strip().upper()
                
                if nueva_version in ["FREE", "VIP", "GOLDEN"]:
                    if nueva_version == "FREE":
                        exito, msg = self.actualizar_suscripcion(nueva_version, "N/A")
                    else:
                        print("\nMetodo de pago:")
                        print("1. PayPal")
                        print("2. Tarjeta de credito")
                        metodo = input("Selecciona: ").strip()
                        
                        if metodo == "1":
                            metodo_pago = "PayPal"
                        elif metodo == "2":
                            metodo_pago = "Tarjeta"
                        else:
                            print("Opcion invalida")
                            continue
                        
                        exito, msg = self.actualizar_suscripcion(nueva_version, metodo_pago)
                    
                    print(msg)
                else:
                    print("Version invalida")
            
            elif opcion == "3":
                print(f"\nNombre: {self.current_user['nombre']}")
                print(f"Email: {self.current_user['email']}")
                print(f"Version: {self.current_user['version']}")
            
            elif opcion == "4":
                if self.is_admin:
                    self.panel_admin()
                else:
                    print("Sesion cerrada")
                    self.current_user = None
                    break
            
            elif opcion == "5":
                if self.is_admin:
                    print("Sesion cerrada")
                    self.current_user = None
                    break
            
            else:
                print("Opcion invalida")
    
    def menu_inicio(self):
        while True:
            print("\n" + "-"*60)
            print("AXONSHIELD v1.1 - PyDroid 3 Edition")
            print("Primeros Auxilios y Seguridad")
            print("-"*60)
            print("Desarrollador: Angel Antonio Carmona Garcia (Fundador)")
            print("Email: ac7280220@gmail.com")
            print("Marca: AXON")
            print("-"*60)
            print("1. Registrarse")
            print("2. Iniciar sesion")
            print("3. Salir")
            print("-"*60)
            
            opcion = input("Opcion: ").strip()
            
            if opcion == "1":
                nombre = input("Nombre completo: ").strip()
                email = input("Email: ").strip()
                password = input("Contraseña: ").strip()
                
                es_admin = (email == "ac7280220@gmail.com")
                
                exito, msg = self.registrar_usuario(nombre, email, password, es_admin)
                print(msg)
            
            elif opcion == "2":
                email = input("Email: ").strip()
                password = input("Contraseña: ").strip()
                
                exito, msg = self.login(email, password)
                print(msg)
                
                if exito:
                    self.menu_usuario()
            
            elif opcion == "3":
                print("Hasta luego!")
                break
            
            else:
                print("Opcion invalida")

if __name__ == "__main__":
    app = AXONSHIELD_APP()
    app.menu_inicio()
