[app]
title = Pikaboo
package.name = pikaboo
package.domain = org.pikaboo
source.dir = .
source.include_exts = py,kv,json,png,jpg,jpeg,webp,mp3
source.exclude_dirs = tests,bin,.venv,.buildozer,.pytest_cache,.vscode
source.exclude_patterns = dry_run.py,android_build_hook.py
version = 1.0.2
requirements = python3==3.12.10,hostpython3==3.12.10,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 26
android.ndk_api = 26
android.archs = arm64-v8a, armeabi-v7a
android.debug_artifact = apk
android.allow_backup = False
p4a.branch = master
p4a.hook = android_build_hook.py

[buildozer]
log_level = 2
warn_on_root = 1
