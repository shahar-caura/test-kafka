#!/usr/bin/env python3
"""Simple Kafka consumer for testing"""

from kafka import KafkaConsumer
import json

def main():
    # Create consumer
    consumer = KafkaConsumer(
        'test-topic',
        bootstrap_servers=['localhost:9092'],
        auto_offset_reset='earliest',  # Start from beginning if no offset
        enable_auto_commit=True,
        group_id='test-consumer-group',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )

    print("Starting consumer... Waiting for messages")
    print("Press Ctrl+C to stop\n")

    try:
        for message in consumer:
            print(f"Received: {message.value}")
            print(f"  -> Partition: {message.partition}, Offset: {message.offset}\n")

    except KeyboardInterrupt:
        print("\nStopping consumer...")
    finally:
        consumer.close()
        print("Consumer closed")

if __name__ == '__main__':
    main()