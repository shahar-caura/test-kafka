## Setup
```bash
#  1. Install kafka-python:
pip install kafka-python

# 2. Start Kafka:
docker-compose up -d
```

## Run the tests

```bash
# Terminal 1 - Start consumer:
python test-consumer.py

# Terminal 2 - Start producer:
python test-producer.py
```

The producer sends a message every 2 seconds. The consumer will receive and display them.

## Features
- Producer: Sends JSON messages with auto-incrementing IDs
- Consumer: Reads from beginning, auto-commits offsets
- Both show partition and offset info
- Clean shutdown with Ctrl+C
