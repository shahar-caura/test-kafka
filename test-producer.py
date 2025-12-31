#!/usr/bin/env python3
"""Simple Kafka producer for testing"""

from kafka import KafkaProducer
import json
import time

def main():
    # Create producer
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    topic = 'test-topic'

    print(f"Starting producer... Sending messages to '{topic}'")
    print("Press Ctrl+C to stop\n")

    try:
        counter = 0
        while True:
            message = {
                'id': counter,
                'message': f'Hello from producer! Message #{counter}',
                'timestamp': time.time()
            }

            # Send message
            future = producer.send(topic, value=message)
            record_metadata = future.get(timeout=10)

            print(f"Sent: {message}")
            print(f"  -> Partition: {record_metadata.partition}, Offset: {record_metadata.offset}\n")

            counter += 1
            time.sleep(2)  # Send a message every 2 seconds

    except KeyboardInterrupt:
        print("\nStopping producer...")
    finally:
        producer.close()
        print("Producer closed")

if __name__ == '__main__':
    main()