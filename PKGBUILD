# Maintainer: Ameyama Izumi <souiken@oneamongus.ca>

pkgname=bakaxl-bunny
pkgver=4.0.2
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
sha256sums=('6d5296156ed09ada5c92392ba489d9492bed3bcd716966d8ba15f1053a44d972')

package() {
  bsdtar -xf "${srcdir}/bakaxl-${pkgver}-linux-${arch}.deb" -C "${srcdir}"
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  echo "Proprietary software. Copyright (c) 2014-2026 BakaXL. All rights reserved." >"$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
