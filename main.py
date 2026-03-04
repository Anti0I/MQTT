import asyncio
from callbacks import (
    OnConnectCallback,
    OnDisconnectCallback,
    OnMessageCallback,
    OnSubscribeCallback,
)
from builders import MQTTClientBuilder, ApplicationBuilder


if __name__ == "__main__":
    stop_event = asyncio.Event()


    mqtt_builder = MQTTClientBuilder(
        on_connect=OnConnectCallback(),
        on_disconnect=OnDisconnectCallback(),
        on_message=OnMessageCallback(),
        on_subscribe=OnSubscribeCallback(),
    )

    app_builder = ApplicationBuilder(stop_event, mqtt_builder)
    app = app_builder.build()

    try:
        app.run()
    except KeyboardInterrupt:
        pass