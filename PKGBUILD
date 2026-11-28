# Maintainer: Pierre Sylla

pkgname=lumen-hue
pkgver=1.1.0
pkgrel=1
pkgdesc="Desktop control for Philips Hue lights (local CLIP v2 API), with screen-sync ambilight"
arch=('any')
url="https://github.com/PierreSylla/Lumen"
license=('GPL-3.0-or-later')
depends=(
  'python'
  'python-requests'
  'python-pywebview'
  'python-pystray'
  'python-pillow'
  'python-gobject'          # pywebview's GTK backend; python-pywebview doesn't pull it
  'webkit2gtk-4.1'
  'libayatana-appindicator' # tray icon
  'openssl'                 # DTLS for screen sync
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
optdepends=(
  'wf-recorder: screen sync capture on Hyprland and Sway'
  'gst-plugin-pipewire: screen sync capture through the desktop portal (GNOME, KDE)'
  'xdg-desktop-portal: screen sync capture through the desktop portal'
  'ffmpeg: screen sync capture on X11'
  'avahi: find the bridge on the local network and follow it across IP changes'
)
# The PyPI sdist ships the UI already built, so no node/npm here.
source=(
  "https://files.pythonhosted.org/packages/source/l/lumen_hue/lumen_hue-$pkgver.tar.gz"
  "lumen.desktop::https://raw.githubusercontent.com/PierreSylla/Lumen/v$pkgver/packaging/lumen.desktop"
)
sha256sums=('1838c53b77e80a8ee463697420e24bfbcd69668f270b8691ee892af649fbddd3'
            '027c1b5249182591170ed42c531ae16268fa1e18f92f9156ae3d286017a05cf1')

build() {
  cd "lumen_hue-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "lumen_hue-$pkgver"
  # The ones that work from an sdist: the others need a paired bridge, a
  # display, node, or the UI sources (test_i18n scans webui/src, not shipped).
  python tests/test_config.py
  python tests/test_sync_signal.py
}

package() {
  cd "lumen_hue-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "$srcdir/lumen.desktop" "$pkgdir/usr/share/applications/lumen.desktop"
}
