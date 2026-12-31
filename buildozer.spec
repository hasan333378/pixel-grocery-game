
[app]

title = Pixel Grocery Store
package.name = pixelgrocery
package.domain = org.hasan333378

source.dir = .
source.include_exts = py,png,jpg,ttf,wav

version = 1.0

requirements = python3==3.10.12,pygame

orientation = landscape
fullscreen = 1

android.arch = arm64-v8a
android.minapi = 23
android.api = 35

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
