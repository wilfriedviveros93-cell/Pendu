[app]

# Nom affiché sous l'icône
title = Pendu

# Identifiant de l'application (org.example.pendu)
package.name = pendu
package.domain = org.example

source.dir = .
source.include_exts = py
source.exclude_dirs = .github, bin, .buildozer

version = 1.0

requirements = python3,kivy==2.3.0

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.build_tools_version = 34.0.0

[buildozer]

log_level = 2
warn_on_root = 1
