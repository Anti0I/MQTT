class OnConnectCallback:
    def __call__(self, client, flags, rc, properties) -> None:
        print("Connected to MQTT Broker")
        client.subscribe("test")


class OnDisconnectCallback:
    def __call__(self, client, packet, exc=None) -> None:
        print("Disconnected from MQTT Broker")


class OnMessageCallback:
    def __call__(self, client, topic, payload, qos, properties) -> int:
        print(f"Received message on '{topic}': {payload.decode('utf-8')}")
        return 0


class OnSubscribeCallback:
    def __call__(self, client, mid, qos, properties) -> None:
        print(f"Subscribed successfully (MID: {mid})")