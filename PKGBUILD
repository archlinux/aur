# Maintainer: Ameyama Izumi <souiken@oneamongus.ca>

pkgname=bakaxl
pkgver=4.0.4
pkgrel=1
pkgdesc="A modern Minecraft launcher"
arch=('x86_64')
url="https://bakaxl.com"
license=('LicenseRef-custom')
depends=(
  'cairo'
  'dbus'
  'libgcc'
  'gdk-pixbuf2'
  'gtk3'
  'hicolor-icon-theme'
  'libsoup3'
  'webkit2gtk-4.1'
  'glib2'
  'glibc'
)
makedepends=(
  'desktop-file-utils'
)

source=("https://github.com/BakaXL-Launcher/BakaXL/releases/download/${pkgver}/bakaxl-${pkgver}-linux-${arch}.deb")
sha256sums=('f7ab50db9ae9d15203ae366d6f5d169f66a48ec8a9893679b1563544c4783452')

package() {
  bsdtar -xf "${srcdir}/bakaxl-${pkgver}-linux-${arch}.deb" -C "${srcdir}"
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  echo "Proprietary software. Copyright (c) 2014-2026 BakaXL. All rights reserved." >"$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
