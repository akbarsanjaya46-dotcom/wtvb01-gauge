[app]
title = WTVB01 Gauge
package.name = wtvb01gauge
package.domain = org.wtvb01
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3,kivy,pyjnius,usb4a,usbserial4a
orientation = portrait
fullscreen = 0

android.permissions = android.permission.USB_PERMISSION
android.features = android.hardware.usb.host
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1
