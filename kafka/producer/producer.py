from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

event = {
    "symbol": "AAPL",
    "price": 193.42,
    "volume": 1203400,
    "timestamp": time.time(),
    "source": "mock_api"
}

producer.send("finance_events_raw", event)
producer.flush()

print("Event sent:", event)

