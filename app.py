import asyncio
from signal import SIGINT, SIGTERM
from asyncio import Event
from gmqtt import Client as MQTTClient


class Application:
    def __init__(
        self,
        stop_event: Event,
        mqtt_client: MQTTClient,
    ) -> None:
        self._event = stop_event
        self._mqtt_client = mqtt_client

    def run(self) -> None:
        loop = asyncio.get_event_loop()
        loop.add_signal_handler(SIGINT, self._ask_exit)
        loop.add_signal_handler(SIGTERM, self._ask_exit)
        loop.run_until_complete(self._main_application_loop())

    def _ask_exit(self) -> None:
        print("Exit requested. Stopping application...")
        self._event.set()

    async def _main_application_loop(self) -> None:
        await self._mqtt_client.connect("localhost", 1883)
        await self._event.wait()
        await self._mqtt_client.disconnect()