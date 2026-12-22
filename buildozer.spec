
[app]

title = JARVIS ULTIMATE V5
package.name = jarvisultimate
package.domain = org.jarvis

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 5.0

requirements = python3,kivy,plyer,pyjnius

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO
android.api = 35
android.minapi = 23
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
