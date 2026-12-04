# Maintainer: sgrue <stefan.gruenberger@gmail.com>

pkgname=simple-audio-recorder
pkgver=1.2.13
pkgrel=1
pkgdesc="Minimal microphone and system audio recorder with MP3/OGG export"
arch=('any')
url="https://github.com/sgrue/simple-audio-recorder"
license=('GPL-3.0-or-later')

depends=(
  'python'
  'python-gobject'
  'pyside6'
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'libpulse'
)

source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  'simple-audio-recorder.desktop'
)
sha256sums=('e946072b1101d0e390d7bb0f6cb9f893dbef67938940ab222cd566d0da853a42'
            'aa8b2af72bc044f5d6d29e332ab4965130e10bb57dc928f6e0216220d359b28a')

package() {
  cd "$srcdir/$pkgname-$pkgver"

  install -Dm644 simple_audio_recorder.py \
    "$pkgdir/usr/share/$pkgname/simple_audio_recorder.py"

  install -Dm644 assets/simple-audio-recorder.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/simple-audio-recorder.svg"

  install -Dm644 "$srcdir/simple-audio-recorder.desktop" \
    "$pkgdir/usr/share/applications/simple-audio-recorder.desktop"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -d "$pkgdir/usr/bin"
  cat >"$pkgdir/usr/bin/simple-audio-recorder" <<'EOF'
#!/bin/sh
exec /usr/bin/python3 /usr/share/simple-audio-recorder/simple_audio_recorder.py "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/simple-audio-recorder"
}
