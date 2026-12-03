
[app]

title = WOBBLE
package.name = wobble
package.domain = org.wobble.game

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,wav,mp3,ogg,ttf

version = 1.0.0

orientation = portrait
fullscreen = 1

requirements = python3,kivy==2.3.1

android.api = 36
android.minapi = 24
android.ndk = 28c
android.ndk_api = 24
android.archs = arm64-v8a

android.accept_sdk_license = True

p4a.bootstrap = sdl2
p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1


