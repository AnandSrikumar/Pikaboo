# Run and install Pikaboo

## Play on Windows

Open PowerShell in the Pikaboo folder and run these commands with Python 3.11.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The Windows build uses the same engine, artwork, and music as the Android app. To run the engine tests, install pytest with `.\.venv\Scripts\python.exe -m pip install pytest`, then run `.\.venv\Scripts\python.exe -m pytest`.

## Build a debug APK with Ubuntu 24.04

On Windows, use WSL2. If you need to install Ubuntu, run `wsl --install -d Ubuntu-24.04` in an administrator PowerShell and complete the distro setup. Use `wsl -l -v` to check that the distro is using WSL 2.

Run the following in Ubuntu 24.04, either in WSL2 or on Linux. The initial setup and build download tools and dependencies. Pikaboo itself runs offline. [Buildozer installation guide](https://buildozer.readthedocs.io/en/latest/installation/)

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-venv \
  autoconf libtool pkg-config zlib1g-dev libncurses-dev libtinfo6 \
  cmake libffi-dev libssl-dev automake autopoint gettext curl
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source ~/.cargo/env
python3 -m venv ~/.venvs/pikaboo-build
source ~/.venvs/pikaboo-build/bin/activate
python -m pip install buildozer setuptools cython==0.29.34
```

Clone the repository into your Linux home directory. On WSL2, building there keeps the build on the Linux filesystem. If you already have a checkout on the Linux filesystem, open that directory and run the build command there.

```bash
git clone https://github.com/AnandSrikumar/Pikaboo.git ~/pikaboo
cd ~/pikaboo
PIP_CONSTRAINT="$PWD/android-build-constraints.txt" buildozer android debug
```

The pip constraint keeps the generated Android build environment on the pip version bundled with Python 3.12.10. This avoids an `open_rich_spinner` import error when python-for-android reuses that environment for the second architecture.

If an earlier build already hit that error, move the generated environment aside before retrying. The compiled libraries can be reused.

```bash
mv -T -n .buildozer/android/platform/build-arm64-v8a_armeabi-v7a/build/venv \
  .buildozer/android/platform/build-arm64-v8a_armeabi-v7a/build/venv.pip-backup
PIP_CONSTRAINT="$PWD/android-build-constraints.txt" buildozer android debug
```

Accept the Android SDK license prompts if they appear. Buildozer prints the generated APK filename and saves it in `bin/`. From WSL, run `explorer.exe bin` to open that folder in Windows File Explorer. [Buildozer quickstart](https://buildozer.readthedocs.io/en/latest/quickstart/)

## Put the APK on your Android phone

The APK requires Android 8.0 or later.

1. Connect the phone via USB and choose **File transfer** on the phone. Copy the generated `.apk` into the phone's **Downloads** folder.
2. On the phone, open the Files app, go to **Downloads**, and tap the APK. If Android asks, allow **Install unknown apps** for the Files app, then return to the installer.
3. Tap **Install**, then **Open**. You can turn off **Install unknown apps** for Files after installation.

If you already use ADB and have enabled USB debugging on the phone, you can install from your computer with `adb install -r path/to/pikaboo.apk`. Replace the example path with the actual filename. [Android ADB guide](https://developer.android.com/tools/adb)

## Bundled media

The original WebP images are included in the project and the APK. The app displays matching PNG copies from `assets/png/` so Android can use its standard PNG and JPEG decoders for all cards. The supplied MP3 is bundled for background music, with a music toggle on the home screen.
