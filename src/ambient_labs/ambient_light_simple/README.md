# Ambient Light Simple Brick

This Brick reads an ambient light sensor periodically and reports the illuminance in lux with a dark/bright state. It is the smallest kind of third-party brick: Python only, with no container, no variables and no dependencies. Without a real sensor it produces a simulated, slowly drifting reading.

## Overview

The Ambient Light Simple Brick allows you to:

- Take illuminance readings at a fixed interval in the background.
- Receive every reading through a callback.
- Classify the environment as dark or bright against a threshold.

## Prerequisites

- **Supported boards**: Arduino® UNO™ Q and Arduino VENTUNO™ Q.
- **Sensor**: optional. Any function returning lux can act as the sensor.

## Code example and usage

```python
from arduino.app_utils import App
from ambient_labs.ambient_light_simple import AmbientLightSimple

def on_reading(reading):
    print(f"{reading['lux']} lux -> {reading['state']}")

light = AmbientLightSimple(on_reading=on_reading, threshold=150)

App.run()
```

## Configuration

The brick has no variables: threshold and period are passed to the constructor, `AmbientLightSimple(threshold=50, period_sec=5)`.

## Methods

- **`read_once()`**: Takes a single reading and returns a dictionary with `lux`, `state` and `threshold`.
- **`last_reading()`**: Returns the most recent reading, or `None` before the first one.

## Errors

- The constructor raises `ValueError` if the threshold is negative or the period is not positive.
- A `read` function that raises stops the loop with the original exception, visible in the app logs.

## License

MPL-2.0. See the `LICENSE` file at the repository root and the SPDX headers in the source files.
