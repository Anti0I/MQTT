import pytest
import asyncio
from unittest.mock import MagicMock, AsyncMock

from callbacks import (
    OnConnectCallback,
    OnDisconnectCallback,
    OnMessageCallback,
    OnSubscribeCallback,
)
from builders import MQTTClientBuilder, ApplicationBuilder
from app import Application


def test_on_connect_callback(capsys):
    client_mock = MagicMock()
    callback = OnConnectCallback()
    
    callback(client_mock, flags=None, rc=None, properties=None)
    
    client_mock.subscribe.assert_called_once_with("test")
    assert "Connected" in capsys.readouterr().out


def test_on_message_callback(capsys):
    client_mock = MagicMock()
    callback = OnMessageCallback()
    
    result = callback(client_mock, topic="test/topic", payload=b"Hello World", qos=0, properties=None)
    
    assert result == 0
    assert "Hello World" in capsys.readouterr().out


def test_builders():
    stop_event = asyncio.Event()
    mqtt_builder = MQTTClientBuilder(
        on_connect=MagicMock(),
        on_disconnect=MagicMock(),
        on_message=MagicMock(),
        on_subscribe=MagicMock(),
    )
    
    app_builder = ApplicationBuilder(stop_event, mqtt_builder)
    app = app_builder.build()
    
    assert isinstance(app, Application)
    assert app._mqtt_client._client_id == "client-id"


@pytest.mark.asyncio
async def test_main_application_loop():
    stop_event = asyncio.Event()
    mqtt_mock = MagicMock()
    mqtt_mock.connect = AsyncMock()
    mqtt_mock.disconnect = AsyncMock()
    
    app = Application(stop_event, mqtt_mock)
    
    async def simulate_exit():
        await asyncio.sleep(0.01)
        app._ask_exit()
        
    asyncio.create_task(simulate_exit())
    await app._main_application_loop()
    mqtt_mock.connect.assert_awaited_once_with("localhost", 1883)
    assert stop_event.is_set() is True
    mqtt_mock.disconnect.assert_awaited_once()