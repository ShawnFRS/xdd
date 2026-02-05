from datetime import datetime
from zoneinfo import ZoneInfo
import json
# Definir las ciudades que queremos consultar
ciudades = {
    "Santiago": "America/Santiago",
    "Nueva York": "America/New_York",
    "Londres": "Europe/London",
    "Tokio": "Asia/Tokyo",
}

print("=" * 50)
print("  🌍 RELOJES MUNDIALES")
print("=" * 50)
print()

# Recorrer cada ciudad y mostrar su hora
for ciudad, zona_horaria in ciudades.items():
    hora_actual = datetime.now(ZoneInfo(zona_horaria))
    
    print(f"📍 {ciudad}")
    print(f"   Hora: {hora_actual.strftime('%H:%M:%S')}")
    print(f"   Fecha: {hora_actual.strftime('%d/%m/%Y')}")
    print(f"   UTC: {hora_actual.strftime('%z')}")
    print()
# Crear una estructura de datos para guardar
datos = {
    "relojes": []
}

# Recorrer cada ciudad y guardar en la estructura
for ciudad, zona_horaria in ciudades.items():
    hora_actual = datetime.now(ZoneInfo(zona_horaria))
    
    datos["relojes"].append({
        "ciudad": ciudad,
        "hora": hora_actual.strftime('%H:%M:%S'),
        "fecha": hora_actual.strftime('%d/%m/%Y'),
        "utc": hora_actual.strftime('%z')
    })
    
    # Guardar en un archivo JSON
with open('relojes.json', 'w', encoding='utf-8') as archivo:
    json.dump(datos, archivo, ensure_ascii=False, indent=2)

print("✅ Archivo relojes.json creado")