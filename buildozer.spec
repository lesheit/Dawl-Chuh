
[app]
title = Dawl Chuh
package.name = dawlchuh
package.domain = com.dawlchuh

source.dir = .
source.include_exts = py,json,jpg,jpeg,png,ogg,wav,mp3,ttf

version = 1.0

requirements = python3,pygame

orientation = landscape
fullscreen = 1

android.minapi = 23
android.api = 35
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True

p4a.bootstrap = sdl2
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1
