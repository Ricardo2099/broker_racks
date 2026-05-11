import paho.mqtt.client as mqtt
import json
from datetime import datetime

BROKER = "localhost"
PORT = 1883

ZONA = "A"
RACK = "A1"

def on_connect(client, userdata, flags, rc):
    print("✅ Conectado al broker, código:", rc)

    topic = f"dc/control/zona/{ZONA}/rack/{RACK}"
    client.subscribe(topic)
    print(f"📡 Suscrito a {topic}")

def on_message(client, userdata, msg):
    print(f"\n📥 Mensaje recibido en {msg.topic}")

    try:
        data = json.loads(msg.payload.decode())
    except:
        print("❌ Error al leer JSON")
        return

    print("Contenido:", data)

    accion = data.get("action")
    command_id = data.get("command_id", "unknown")

    if accion == "soft_reboot":
        print("🔄 Simulando SOFT REBOOT")
    elif accion == "hard_shutdown":
        print("⛔ Simulando HARD SHUTDOWN")
    else:
        print("⚠️ Acción desconocida")

    # Enviar ACK
    ack_topic = f"dc/ack/zona/{ZONA}/rack/{RACK}"

    ack = {
        "command_id": command_id,
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat()
    }

    client.publish(ack_topic, json.dumps(ack))
    print(f"✅ ACK enviado a {ack_topic}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("⏳ Esperando mensajes...")
client.loop_forever()