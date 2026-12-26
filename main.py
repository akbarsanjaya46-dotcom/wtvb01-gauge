from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, Line, Ellipse
from kivy.clock import Clock
import struct, threading, time, math

def crc(data):
    c = 0xFFFF
    for b in data:
        c ^= b
        for _ in range(8):
            c = (c >> 1) ^ 0xA001 if c & 1 else c >> 1
    return struct.pack('<H', c)

class Gauge(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.nilai = 0.0
        self.angka = []
        for i in range(11):
            lab = Label(text="%.1f" % (i / 10), size=(60, 30))
            self.angka.append(lab)
            self.add_widget(lab)
        self.bind(pos=self.gambar, size=self.gambar)

    def gambar(self, *a):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        r = min(self.width, self.height) * 0.40
        with self.canvas:
            Color(0.2, 0.2, 0.2)
            Line(circle=(cx, cy, r), width=3)
            for i in range(11):
                v = i / 10
                ang = math.radians(225 - v * 270)
                Color(1, 0.2, 0.2) if v >= 0.7 else Color(1, 1, 1)
                Line(points=[cx + math.cos(ang)*r*0.85,
                             cy + math.sin(ang)*r*0.85,
                             cx + math.cos(ang)*r,
                             cy + math.sin(ang)*r], width=2)
            ang = math.radians(225 - min(self.nilai, 1.0) * 270)
            Color(1, 0.6, 0)
            Line(points=[cx, cy, cx + math.cos(ang)*r*0.8,
                         cy + math.sin(ang)*r*0.8], width=4)
            Color(1, 1, 1)
            Ellipse(pos=(cx-12, cy-12), size=(24, 24))
        for i, lab in enumerate(self.angka):
            ang = math.radians(225 - (i / 10) * 270)
            lab.center = (cx + math.cos(ang)*r*0.68,
                          cy + math.sin(ang)*r*0.68)

class GaugeApp(App):
    def build(self):
        self.gauge = Gauge(size_hint=(1, 0.75))
        self.info = Label(text="Mencari adapter...",
                          size_hint=(1, 0.25), font_size='20sp')
        box = BoxLayout(orientation='vertical')
        box.add_widget(self.gauge)
        box.add_widget(self.info)
        Clock.schedule_once(self.buka, 1)
        return box

    def buka(self, dt):
        try:
            from usb4a import usb
            from usbserial4a import serial4a
            devices = usb.get_usb_device_list()
            if not devices:
                self.info.text = "Adapter tidak terdeteksi\nColok OTG lalu buka ulang"
                return
            dev = devices[0]
            if not usb.has_usb_permission(dev):
                usb.request_usb_permission(dev)
                self.info.text = "Izinkan USB, lalu buka ulang aplikasi"
                return
            self.port = serial4a.get_serial_port(
                dev.getDeviceName(), 9600, 8, 'N', 1)
            threading.Thread(target=self.loop, daemon=True).start()
        except Exception as e:
            self.info.text = "Error: " + str(e)

    def loop(self):
        while True:
            try:
                req = bytes([0x50, 0x03, 0x00, 0x34, 0x00, 0x0D])
                self.port.write(req + crc(req))
                data = self.port.read(31)
                if data and len(data) >= 31:
                    reg = struct.unpack('>13H', data[3:29])
                    vx, vy, vz = reg[6]/100, reg[7]/100, reg[8]/100
                    ips = max(vx, vy, vz) * math.sqrt(2) / 25.4
                    teks = ("%.3f IPS peak\nVX=%.2f VY=%.2f VZ=%.2f mm/s"
                            "\nSuhu=%.1f C" % (ips, vx, vy, vz, reg[12]/100))
                    Clock.schedule_once(
                        lambda dt, i=ips, t=teks: self.update(i, t))
            except Exception as e:
                Clock.schedule_once(
                    lambda dt, e=e: setattr(self.info, 'text', str(e)))
                time.sleep(1)
            time.sleep(0.3)

    def update(self, ips, teks):
        self.gauge.nilai = ips
        self.gauge.gambar()
        self.info.text = teks

GaugeApp().run()
