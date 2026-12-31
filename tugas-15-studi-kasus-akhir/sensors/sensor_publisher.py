"""
Tugas 15 - Simulasi Sensor Smart City

Beberapa "sensor" (thread berbeda) mengirim data periodik ke RabbitMQ.
Pastikan `docker compose up -d` sudah jalan.
"""

import pika
import json
import random
import threading
import time

QUEUE_NAME = "data_sensor"

SENSOR_LIST = [
    {"id": "sensor-lampu-01", "tipe": "lampu_jalan"},
    {"id": "sensor-udara-01", "tipe": "kualitas_udara"},
    {"id": "sensor-parkir-01", "tipe": "okupansi_parkir"},
]


def buat_channel():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    return connection, channel


def baca_nilai_sensor(tipe: str) -> float:
    if tipe == "lampu_jalan":
        return float(random.choice([0, 1]))
    elif tipe == "kualitas_udara":
        return round(random.uniform(20, 200), 2)
    elif tipe == "okupansi_parkir":
        return float(random.randint(0, 50))
    return round(random.uniform(0, 100), 2)


def jalankan_sensor(sensor: dict):
    connection, channel = buat_channel()
    try:
        while True:
            pesan = {
                "sensor_id": sensor["id"],
                "tipe": sensor["tipe"],
                "nilai": baca_nilai_sensor(sensor["tipe"]),
                "timestamp": time.time(),
            }
            channel.basic_publish(
                exchange="",
                routing_key=QUEUE_NAME,
                body=json.dumps(pesan),
                properties=pika.BasicProperties(
                    delivery_mode=2,
                    content_type="application/json",
                ),
            )
            print(f"[{sensor['id']}] Terkirim: {pesan}")
            time.sleep(random.uniform(2, 5))
    finally:
        connection.close()


def main():
    threads = []
    for sensor in SENSOR_LIST:
        t = threading.Thread(target=jalankan_sensor, args=(sensor,), daemon=True)
        threads.append(t)
        t.start()

    print(
        f"{len(SENSOR_LIST)} sensor berjalan, kirim data ke queue '{QUEUE_NAME}'. "
        "Ctrl+C untuk berhenti."
    )
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nSimulasi sensor dihentikan.")


if __name__ == "__main__":
    main()
