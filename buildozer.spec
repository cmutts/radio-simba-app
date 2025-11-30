[app]
title = Radio Simba
package.name = radiosimba
package.domain = radiosimba.ug
source.dir = .
source.include_exts = py,png,jpg
version = 1.0.0
requirements = python3,kivy,android,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,WAKE_LOCK
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 0