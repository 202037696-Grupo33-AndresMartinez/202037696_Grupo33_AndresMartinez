"""Mapa de registros del sensor MPU6050 y consulta segura mediante .get()."""

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100,
    },
}


def consultar_registro(direccion, mapa_registros=REGISTRO_MPU):
    """Devuelve los datos del registro si existe o None si no existe."""
    return mapa_registros.get(direccion.strip())


def ejecutar_consulta_interactiva(max_intentos=3):
    """Consulta registros por direccion hexadecimal con limite de intentos."""
    intentos = 0

    print("--- SISTEMA DE CONSULTA DE REGISTROS MPU6050 ---")

    while intentos < max_intentos:
        intentos += 1
        direccion = input(
            f"\n[Intento {intentos}/{max_intentos}] "
            "Ingrese la direccion hexadecimal del registro (ej. 0x3B): "
        ).strip()

        datos_registro = consultar_registro(direccion)

        if datos_registro:
            print(f"\n>>> ¡Registro encontrado! Especificaciones de {direccion}:")
            print(f"  Nombre del registro: {datos_registro.get('register_name')}")
            print(f"  Mascara de bits: {hex(datos_registro.get('bit_mask'))}")
            print(
                f"  Tasa de muestreo: {datos_registro.get('sampling_rate')} Hz"
            )
            break

        print(
            f"ERROR: La direccion '{direccion}' no existe en el mapa de "
            "memoria del MPU6050."
        )

        if intentos == max_intentos:
            print(
                "\n[!] Limite de intentos alcanzado. Finalizando consulta por "
                "seguridad."
            )

    print("\n--- FIN DE LA CONSULTA ---")


if __name__ == "__main__":
    ejecutar_consulta_interactiva()