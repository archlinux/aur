# Maintainer: coxackie

pkgname=wljs-notebook-bin
pkgver=3.4.0
pkgrel=1
pkgdesc="WLJS Notebook – interactive notebook for Wolfram Language / Wolfram Engine"
arch=('x86_64')
url="https://wljs.io"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib' 'at-spi2-core' 'bash' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
  'hicolor-icon-theme' 'libcups' 'libgcc' 'libnotify' 'libsecret' 'libuv' 'libx11'
  'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
  'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'wolframengine' 'xdg-utils'
)
optdepends=(
  'nodejs: JavaScript module cells (.mjs)'
  'python: Python cells'
  'python-numpy: NumPy array support in Python cells'
)
provides=('wljs-notebook')
# WXFC and WXFPython ship checksums for their prebuilt native helpers.
options=('!strip' '!debug')
source=("https://github.com/JerryI/wolfram-js-frontend/releases/download/v${pkgver}/wljs-notebook-${pkgver}-amd64-gnulinux.deb")
sha256sums=('03f427a1c8dca8999ca45f081d822a2834918608d327cc382ac20262bff12439')

package() {
  local app="$pkgdir/opt/wljs-notebook/resources/app"

  # makepkg invokes bsdtar with LANG=C, but release-note screenshots use U+202F.
  export LC_ALL=C.UTF-8

  # makepkg already unpacked the .deb. Keep all Linux x86-64 LibraryLink ABIs.
  bsdtar -xf data.tar.xz -C "$pkgdir" \
    --exclude='Linux-ARM64*' --exclude='MacOSX-*' --exclude='Windows-*' \
    --exclude='CSockets/Fallback/wsockets.*' \
    --exclude='Electron/trackpad-utils' --exclude='mica-electron/src/*.node' \
    --exclude='*.map' --exclude={test,tests,Tests,benchmarks,Benchmarks} \
    --exclude='cssesc/man' --exclude='usr/share/doc' --exclude='resources/apparmor-profile'

  find "$app" -type d -empty -delete

  # Clear stray execute bits without disabling Electron or the native workers.
  find "$app" -type f -perm /111 \
    \( -ipath '*/fonts/*' -o -name '*.json' -o -name 'rollup.config.mjs' -o -name LICENSE \) \
    -exec chmod 644 {} +

  install -d "$pkgdir/usr/bin"
  ln -s /opt/wljs-notebook/wljs-notebook "$pkgdir/usr/bin/wljs-notebook"
}

