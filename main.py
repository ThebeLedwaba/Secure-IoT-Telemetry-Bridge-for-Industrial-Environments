import network
import time
from machine import Pin, ADC
import dht
from neopixel import NeoPixel
from umqtt.simple import MQTTClient
import ujson

# --- Configuration ---
WIFI_SSID = "Wokwi-GUEST"
WIFI_PASS = ""
MQTT_BROKER = "broker.hivemq.com"
MQTT_TOPIC = "pico/telemetry"
CLIENT_ID = "pico-iot-node-12345"

# --- Pins ---
DHT_PIN = Pin(15)
LDR_PIN = ADC(26) # GP26 is ADC0
NEO_PIN = Pin(16)
NUM_PIXELS = 16

# --- Objects ---
sensor = dht.DHT22(DHT_PIN)
np = NeoPixel(NEO_PIN, NUM_PIXELS)

def connect_wifi():
    print("Connecting to WiFi...", end="")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(WIFI_SSID, WIFI_PASS)
    while not wlan.isconnected():
        print(".", end="")
        time.sleep(0.5)
    print(" Connected!")
    print(wlan.ifconfig())

def connect_mqtt():
    print(f"Connecting to MQTT Broker {MQTT_BROKER}...", end="")
    try:
        client = MQTTClient(CLIENT_ID, MQTT_BROKER)
        client.connect()
        print(" Connected!")
        return client
    except Exception as e:
        print(f" Failed: {e}")
        return None

def update_neopixel(temp):
    # Logic: <25 Blue, 25-30 Green, >30 Red
    color = (0, 0, 0)
    if temp < 25:
        color = (0, 0, 100) # Blue
    elif temp < 30:
        color = (0, 100, 0) # Green
    else:
        color = (100, 0, 0) # Red
    
    for i in range(NUM_PIXELS):
        np[i] = color
    np.write()

def main():
    # Boot animation
    np.fill((50, 50, 50))
    np.write()
    time.sleep(1)
    np.fill((0, 0, 0))
    np.write()

    connect_wifi()
    client = connect_mqtt()

    while True:
        try:
            # 1. Read Sensors
            sensor.measure()
            temp = sensor.temperature()
            hum = sensor.humidity()
            
            # ADC reading 0-65535, typical LDR: High light -> Low resistance -> High voltage -> High val
            light_raw = LDR_PIN.read_u16() 
            
            # 2. Update Visuals
            update_neopixel(temp)

            # 3. Publish Data
            payload = {
                "temp": temp,
                "hum": hum,
                "light": light_raw,
                "uptime": time.ticks_ms()
            }
            msg = ujson.dumps(payload)
            print(f"Publishing: {msg}")
            
            if client:
                client.publish(MQTT_TOPIC, msg)
            
        except OSError as e:
            print(f"Sensor Error: {e}")
        except Exception as e:
            print(f"Error: {e}")
            # Try reconnect logic if needed
            if client:
                try: 
                    client.connect()
                except: pass

        time.sleep(5)

if __name__ == "__main__":
    main()
