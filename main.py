# main.py
from sistema import Cliente, ReservaSala, AlquilerEquipo, Asesoria, Reserva, ClienteInvalidoError, ReservaError, logging

def ejecutar_pruebas():
    print("=== INICIANDO SIMULACIÓN DE 10 OPERACIONES (MODO SOLO) ===\n")
    
    # --- CASO 1: Registro de Cliente Válido ---
    try:
        c1 = Cliente(1, "Juan Perez", "juan@mail.com")
        print("[OK] Caso 1: Cliente creado con éxito.")
        logging.info("Caso 1: Cliente creado con éxito.")
    except Exception as e:
        logging.error(f"Caso 1 falló inesperadamente: {e}")

    # --- CASO 2: Registro de Cliente Inválido (Fuerza el error) ---
    try:
        c2 = Cliente(2, "Pedro Picapiedra", "pedro_sin_correo")
    except ClienteInvalidoError as e:
        print(f"[ERROR CONTROLADO] Caso 2: Capturado error de email inválido -> {e}")
        logging.warning(f"Caso 2 esperado: {e}")

    # --- CASO 3: Creación de Servicio de Sala y Reserva Exitosa ---
    try:
        sala = ReservaSala(id_servicio=101, costo_base=50.0)
        r1 = Reserva(id_reserva=501, cliente=c1, servicio=sala, horas=3, es_fin_de_semana=True)
        print(f"[OK] Caso 3: Reserva de sala creada. Costo total: ${r1.costo_total}")
        logging.info(f"Caso 3: Reserva {r1.id_reserva} exitosa.")
    except Exception as e:
        logging.error(f"Caso 3 falló: {e}")

    # --- CASO 4: Intento de Reserva con datos inconsistentes (Fuerza error) ---
    try:
        asesoria_top = Asesoria(id_servicio=103, costo_base=100.0)
        r2 = Reserva(id_reserva=502, cliente=c1, servicio=asesoria_top, horas=-2)
    except ReservaError as e:
        print(f"[ERROR CONTROLADO] Caso 4: Capturado error en reserva -> {e}. Causa original: {e.__cause__}")
        logging.warning(f"Caso 4 esperado: {e} | Causa: {e.__cause__}")

    # --- CASO 5: Confirmar Reserva Cancelada (Operación no permitida) ---
    try:
        sala_libre = ReservaSala(id_servicio=102, costo_base=30.0)
        r3 = Reserva(id_reserva=503, cliente=c1, servicio=sala_libre, horas=2)
        r3.cancelar()
        r3.confirmar() # Esto debería fallar
    except ReservaError as e:
        print(f"[ERROR CONTROLADO] Caso 5: No se pudo confirmar la reserva -> {e}")
        logging.warning(f"Caso 5 esperado: {e}")

    # --- CASO 6: Alquiler de Equipo Exitoso con Descuento ---
    try:
        laptop = AlquilerEquipo(id_servicio=104, costo_base=25.0)
        r4 = Reserva(id_reserva=504, cliente=c1, servicio=laptop, dias=5, descuento=0.10)
        print(f"[OK] Caso 6: Alquiler de equipo con descuento. Costo total: ${r4.costo_total}")
        logging.info(f"Caso 6: Reserva {r4.id_reserva} exitosa con descuento.")
    except Exception as e:
        logging.error(f"Caso 6 falló: {e}")

    # --- CASO 7: Modificación de Cliente Inválida (Encapsulación) ---
    try:
        c1.email = "correo_roto_despues"
    except ClienteInvalidoError as e:
        print(f"[ERROR CONTROLADO] Caso 7: Intento de cambiar a email inválido bloqueado -> {e}")
        logging.warning(f"Caso 7 esperado: {e}")

    # --- CASO 8: Asesoría Técnica Exitosa ---
    try:
        profe_asesor = Asesoria(id_servicio=105, costo_base=80.0)
        r5 = Reserva(id_reserva=505, cliente=c1, servicio=profe_asesor, horas=4)
        print(f"[OK] Caso 8: Asesoría agendada con éxito. Costo total: ${r5.costo_total}")
        logging.info(f"Caso 8: Reserva {r5.id_reserva} de asesoría exitosa.")
    except Exception as e:
        logging.error(f"Caso 8 falló: {e}")

    # --- CASO 9: Cancelación Correcta de una Reserva ---
    try:
        sala_eventos = ReservaSala(id_servicio=106, costo_base=120.0)
        r6 = Reserva(id_reserva=506, cliente=c1, servicio=sala_eventos, horas=5)
        r6.cancelar()
        print(f"[OK] Caso 9: Reserva {r6.id_reserva} cancelada correctamente. Estado actual: {r6.estado}")
        logging.info(f"Caso 9: Cancelación de reserva exitosa.")
    except Exception as e:
        logging.error(f"Caso 9 falló: {e}")

    # --- CASO 10: Reserva Fallida por falta de parámetros requeridos ---
    try:
        # No le pasamos los días al alquiler de equipo, forzando un error en el cálculo
        equipo_misterioso = AlquilerEquipo(id_servicio=107, costo_base=15.0)
        r7 = Reserva(id_reserva=507, cliente=c1, servicio=equipo_misterioso, parametro_inventado=True)
    except ReservaError as e:
        print(f"[ERROR CONTROLADO] Caso 10: Error por parámetros inválidos -> {e}")
        logging.warning(f"Caso 10 esperado: {e}")

    print("\n=== SIMULACIÓN FINALIZADA. Revisa el archivo 'app_logs.log' ===")

if __name__ == "__main__":
    ejecutar_pruebas()