"""
=============================================================================
Nombre del script: Automatización de conexión SSH para equipos de red
Descripción: Script básico utilizando la librería Netmiko para conectarse 
             a un dispositivo de red de forma remota, ejecutar un comando 
             de diagnóstico y mostrar el resultado por consola.
Requisitos: 
    - Tener instalado Python y la librería Netmiko (`pip install netmiko`)
    - Habilitar el servicio SSH en el dispositivo destino.
Uso: Modificar los datos del diccionario 'dispositivo_cisco' con la IP,
     usuario y contraseña reales antes de ejecutar.
=============================================================================
"""





from netmiko import ConnectHandler

dispositivo_cisco = {
    'device_type': 'autodetect', 
    'ip': '127.0.0.1',           
    'username': 'TU_USUARIO_DE_WINDOWS',
    'password': 'TU_CONTRASEÑA_DE_WINDOWS',
    'port': 22,
}

print("Conectándose al dispositivo...")

try:
    conexion = ConnectHandler(**dispositivo_cisco)
    print("¡Conexión exitosa!")

    output = conexion.send_command("dir")
    print("\n--- Resultado del comando ---")
    print(output)   

    conexion.disconnect()

except Exception as error:
    print(f"No se pudo establecer la conexión: {error}")