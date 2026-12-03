
[app]

title = WOBBLE

package.name = wobble

package.domain = org.wobble.game

source.dir = .

source.include_exts = py,kv,png,jpg,jpeg,atlas,json,wav

version = 1.0.0

requirements = python3,kivy==2.3.1,charset-normalizer==2.1.1

orientation = portrait

fullscreen = 1

android.api = 36

android.minapi = 24

android.ndk = 28c

android.archs = arm64-v8a

android.accept_sdk_license = True

[buildozer]

log_level = 2

warn_on_root = 1
