# Sentinel-Wireless-Node

**Secure IoT Telemetry Bridge for Industrial Environments**

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Platform](https://img.shields.io/badge/platform-RP2040-purple.svg) ![Language](https://img.shields.io/badge/language-MicroPython-yellow.svg)

## Overview
**Sentinel-Wireless-Node** is a lightweight, high-efficiency telemetry module powered by the **Raspberry Pi Pico W**. Designed to operate as a distributed sensor point within the Sentinel ecosystem, it wirelessly aggregates environmental data and transmits it to central message brokers via MQTT.

It features continuous temperature and humidity monitoring, ambient light detection, and a localized visual status ring for immediate "at-a-glance" health diagnostics.

## System Architecture

### Schematic Diagram
![Schematic](assets/schematic.png)

## Key Features
- **Wireless Telemetry**: Native WiFi (CYW43439) integration for seamless MQTT payload delivery.
- **Visual Heath Monitor**: 16-LED NeoPixel ring providing color-coded environmental feedback (Blue: Cold, Green: Nominal, Red: Hot).
- **Multi-Factor Sensing**:
    - **DHT22**: Temperature/Humidity data.
    - **LDR**: Analog ambient light level monitoring for lighting efficiency analysis.
- **Fail-Safe Connectivity**: Robust MQTT client with auto-reconnect logic.

## Technical Specifications

### Bill of Materials (BOM)
| Component | Qty | Description | Ref |
| :--- | :--- | :--- | :--- |
| **Pico W** | 1 | RP2040 Dual-Core MCU + WiFi | U1 |
| **DHT22** | 1 | Digital Temp/Humidity Sensor | U2 |
| **LDR** | 1 | Light Dependent Resistor | LDR1 |
| **NeoPixel Ring** | 1 | 16-Bit WS2812B RGB LED Ring | LED1 |
| **Resistor** | 2 | 10kΩ (Pull-up & Divider) | R1, R2 |
| **Resistor** | 1 | 330Ω (Data Line Protection) | R3 |
| **Capacitor** | 1 | 1000µF (Power Buffering) | C1 |

### Pin Configuration
| Interface | Component | GPIO Pin | Notes |
| :--- | :--- | :--- | :--- |
| **Digital In** | DHT22 Data | GPIO 15 | Pull-up req. |
| **Analog In** | LDR Divider | GPIO 26 | ADC0 |
| **Digital Out** | NeoPixel Data | GPIO 16 | DIN |
| **Power** | 5V Bus | VBUS | Used for NeoPixels |
| **Power** | 3.3V Reg | 3V3(OUT) | Logic/Sensors |

## Quick Start
1. **Flash MicroPython**: Install the latest MicroPython firmware on your Pico W.
2. **Setup**:
   - Copy `main.py`, `boot.py`, and `lib/` folder to the Pico.
   - Edit `main.py` to set your `WIFI_SSID` and `MQTT_BROKER`.
3. **Run**:
   - Reset the board. The NeoPixel ring will initialize, and data will begin streaming to `pico/telemetry`.

## Simulation
This project is fully ready for **Wokwi**. Open `diagram.json` in VS Code to simulate the WiFi and Sensor mesh network instantly.
