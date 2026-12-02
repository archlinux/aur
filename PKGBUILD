# Maintainer: lumexren <lumexren@gmail.com>

pkgname=animecix-desktop
pkgver=0.1.36
pkgrel=1
pkgdesc="Animecix Desktop Application"
arch=('x86_64')
url="https://github.com/CaptainSP/animecix-desktop-2"
conflicts=('animecix-desktop')
provides=("animecix-desktop=$pkgver")
license=('MIT')
depends=('gtk3' 'desktop-file-utils' 'openssl' 'at-spi2-atk' 'libcurl-gnutls' 'libsm' 'nss' 'libxss' 'libnotify')
source=("animecix-${pkgver}.deb::${url}/releases/download/v${pkgver}/animecix_${pkgver}_amd64.deb")
sha256sums=('c0f313b7130e2724bd9794aa026e2282b4fc9fe2d165a1e9fbe8142d9bd3fcef')

prepare() {
  bsdtar -xf "animecix-${pkgver}.deb" data.tar.zst
  bsdtar -xf data.tar.zst
}

package() {
  cp -a usr "${pkgdir}/"

  chmod +x "${pkgdir}/usr/lib/animecix/AnimeciX"
  chmod +x "${pkgdir}/usr/bin/animecix"
}
