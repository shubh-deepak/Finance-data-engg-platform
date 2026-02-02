from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "finance_events_raw",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest"
)

for message in consumer:
    print("Received:", message.value)

