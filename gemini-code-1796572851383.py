"""Simulacion de logica de control de temperatura para autoclave (MAX31855)."""


def simular_control_autoclave(
    temperatura_inicial=110.0,
    max_iteraciones=15,
):
    """Ejecuta la simulacion de control termico con limite de iteraciones."""
    temperatura = temperatura_inicial
    sistema_activo = True
    iteraciones = 0
    historial = []

    print("--- INICIO DE MONITOREO DE AUTOCLAVE ---")

    while sistema_activo and iteraciones < max_iteraciones:
        iteraciones += 1
        print(f"\nMuestreo #{iteraciones} | Temp Actual: {temperatura:.1f} °C")

        if temperatura > 130:
            estado = "ALERTA CRÍTICA: Parada de emergencia"
            sistema_activo = False
        elif temperatura < 115:
            estado = "Estado: Calentando autoclave"
            temperatura += 2
        elif temperatura <= 121:
            estado = "Estado: Fase estable de esterilizacion"
            temperatura += 1
        else:
            estado = "Estado: Enfriamiento activo"
            temperatura -= 3

        print(estado)
        historial.append((iteraciones, temperatura, estado))

    print("\n--- FIN DE LA SIMULACION ---")
    return historial


if __name__ == "__main__":
    simular_control_autoclave()