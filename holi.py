from datetime import datetime
from zoneinfo import ZoneInfo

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