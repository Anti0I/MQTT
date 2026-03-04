from asyncio import Event
from typing import Callable
from gmqtt import Client as MQTTClient
from app import Application


class MQTTClientBuilder:
    def __init__(
        self,
        on_connect: Callable,
        on_disconnect: Callable,
        on_message: Callable,
        on_subscribe: Callable,
    ) -> None:
        self._on_connect = on_connect
        self._on_disconnect = on_disconnect
        self._on_message = on_message
        self._on_subscribe = on_subscribe

    def build(self) -> MQTTClient:
        client = MQTTClient("client-id")
        client.on_connect = self._on_connect
        client.on_disconnect = self._on_disconnect
        client.on_message = self._on_message
        client.on_subscribe = self._on_subscribe
        return client


class ApplicationBuilder:
    def __init__(
        self,
        stop_event: Event,
        mqtt_client_builder: MQTTClientBuilder,
    ) -> None:
        self._stop_event = stop_event
        self._mqtt_client_builder = mqtt_client_builder

    def build(self) -> Application:
        client = self._mqtt_client_builder.build()
        return Application(self._stop_event, client)