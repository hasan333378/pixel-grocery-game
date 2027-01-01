[app]

title = my shop
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/loading.png
package.name = pixelgrocery
android.release_artifact = apk
package.domain = org.hasan333378

source.dir = .
source.include_exts = py,png,jpg,jpeg,ttf,wav,mp3

version = 1.3

requirements = python3==3.10.12,hostpython3==3.10.12,pygame-ce

orientation = portrait
fullscreen = 1

android.archs = arm64-v8a
android.api = 35
android.minapi = 23
android.ndk = 25b
android.ndk_api = 23

android.skip_update = True
android.accept_sdk_license = True

p4a.fork = AnGlonchas
p4a.branch = develop
p4a.commit = a54e9af8dcb5616f361c74cd2fbc5cb4c7ae952b

[buildozer]

log_level = 2
warn_on_root = 1
