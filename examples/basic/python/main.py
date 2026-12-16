# SPDX-FileCopyrightText: Copyright (C) Arduino s.r.l. and/or its affiliated companies
#
# SPDX-License-Identifier: MPL-2.0

from arduino.app_utils import App
from ambient_labs.ambient_light_simple import AmbientLightSimple


def on_reading(reading):
    print(f"{reading['lux']} lux -> {reading['state']}")


light = AmbientLightSimple(on_reading=on_reading, threshold=150)

App.run()
