"""Sistema integrado de monitoreo de autoclave y consulta de registros MPU6050."""

from control_autoclave_t2 import simular_control_autoclave
from registros_mpu6050_t3 import REGISTRO_MPU, consultar_registro


def iniciar_sistema_integrado():
    """Ejecuta la integracion de modulos de control y consulta de registros."""
    historial_termico = simular_control_autoclave(
        temperatura_inicial=110.0,
        max_iteraciones=15,
    )
    registro_energia = consultar_registro("0x6B", REGISTRO_MPU)
    return {
        "muestreos_autoclave": len(historial_termico),
        "registro_muestra": registro_energia,
    }


if __name__ == "__main__":
    iniciar_sistema_integrado()