from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092', 
    value_serializer=lambda v: json.dumps(v).encode('utf-8'))


while True:
    data = {'id': random.randint(1, 100),
            'amount': round(random.random(), 2),
            'currency': random.choice(['USD', 'EUR', 'GBP']),
            'timestamp': time.time()}
    producer.send('transactions', value=data)
    print(f'Sent: {data}')
    time.sleep(1)
