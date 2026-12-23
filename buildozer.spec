[app]
title = Mi Juego Pygame
package.name = mijuegopygame
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,jpeg,ogg,wav,mp3,ttf,json

version = 0.1
requirements = python3,pygame,pyjnius

orientation = landscape
fullscreen = 1

android.permissions = VIBRATE
android.archs = arm64-v8a, armeabi-v7a

android.api = 33
android.minapi = 21
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
