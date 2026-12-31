# Maintainer: Dardrai <26252703+Dardrai@users.noreply.github.com>

pkgname=fennecpace
pkgver=0.5.2
pkgrel=1
pkgdesc='Controls FTMS treadmills over Bluetooth (early development, includes a simulator)'
arch=('x86_64')
url='https://github.com/FennecPace/FennecPace'
license=('GPL-3.0-or-later')
# The UI toolkit loads the wayland, x11 and GL libraries at run time.
depends=('alsa-lib' 'dbus' 'fontconfig' 'glibc' 'hicolor-icon-theme'
         'libgcc' 'libglvnd' 'libstdc++' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11'
         'libxrender' 'wayland')
makedepends=('cargo')
optdepends=('bluez: Bluetooth treadmill connection and the foot pod (send speed to a watch)'
            'speech-dispatcher: voice cues when the built-in voice cannot speak (spd-say)'
            'espeak-ng: voice cues when the built-in voice cannot speak, without speech-dispatcher'
            'gst-plugin-pipewire: scan codes with cameras that only PipeWire has (newer notebooks)')
options=('!lto' '!debug')
# The built-in voice and its runtime library, as pinned in packaging/voice/fetch.sh. The file
# names are the ones that script looks for in its cache, so it downloads nothing.
_voice_rev=5e5cbfd83ff2692b1220d72e3effc4a4a62c6dd7
_ort_version=1.32.0
_voice_url="https://huggingface.co/rhasspy/piper-voices/resolve/$_voice_rev/en/en_US/kathleen/medium"
_ort="onnxruntime-linux-x64-$_ort_version.tgz"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "en_US-kathleen-medium-$_voice_rev.onnx::$_voice_url/en_US-kathleen-medium.onnx"
        "en_US-kathleen-medium-$_voice_rev.onnx.json::$_voice_url/en_US-kathleen-medium.onnx.json"
        "https://github.com/microsoft/onnxruntime/releases/download/v$_ort_version/$_ort")
noextract=("$_ort")
sha256sums=('334593c190fca8a6430352680b25095e709bb9b243ece5644f6c80470f832447'
            '173115e17ff8efb7aa895a4957fb0bccf7c6d9048d82f8c5821902a68f959cc3'
            '9cb87b28715abfe6d73a70df52283fe29849950ecce74d2c36556db91d93c124'
            'bb169b7e374731730d2ae406fb39de7be4b315f413a9132efe896261c31bb503')

prepare() {
  cd "FennecPace-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "FennecPace-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/build"
  cargo build --release --locked --features fennecpace/voice \
    -p fennecpace -p fennecpace-scan -p fennecpace-devtool
  VOICE_CACHE="$srcdir" bash packaging/voice/fetch.sh linux target/release
}

package() {
  cd "FennecPace-$pkgver"
  local size
  install -Dm755 -t "$pkgdir/usr/bin" target/release/{fennecpace,fennecpace-scan,fennecpace-dev}
  install -Dm644 -t "$pkgdir/usr/lib/fennecpace/voice" target/release/voice/*
  install -Dm644 -t "$pkgdir/usr/share/applications" packaging/linux/fennecpace.desktop
  install -Dm644 -t "$pkgdir/usr/share/mime/packages" packaging/linux/fennecpace.xml
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps" \
      "packaging/icons/hicolor/${size}x$size/fennecpace.png"
  done
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE \
    packaging/licences/THIRD-PARTY-LICENSES.txt
  install -Dm644 target/release/voice/NOTICE.txt "$pkgdir/usr/share/licenses/$pkgname/VOICE-NOTICE.txt"
}
