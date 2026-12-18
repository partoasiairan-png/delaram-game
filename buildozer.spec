

[app]

title = Donyaye Delaram

package.name = delaramgame
package.domain = org.ahangarigame

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,mp3,wav,ogg

version = 1.0

requirements = python3,kivy

p4a.branch = develop

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.skip_update = True
android.accept_sdk_license = True

android.archs = arm64-v8a, armeabi-v7a
[buildozer]

log_level = 2
warn_on_root = 1
