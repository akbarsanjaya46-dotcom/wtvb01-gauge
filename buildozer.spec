[app]
title = WTVB01 Gauge
package.name = wtvb01gauge
package.domain = org.wtvb01
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,pyjnius==1.6.1,usb4a,usbserial4a
orientation = portrait
fullscreen = 0

android.permissions = android.permission.USB_PERMISSION
android.features = android.hardware.usb.host
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.branch = v2024.01.21
android.enable_androidx = False

[buildozer]
log_level = 2
warn_on_root = 1
