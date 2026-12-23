# Maintainer: xxanqw <70416831+xxanqw@users.noreply.github.com>
pkgname=spotvoreny-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Ukrainian desktop client for Spotify with Soloist and librespot'
arch=('x86_64')
url='https://github.com/xxanqw/spotvoreny'
license=('LicenseRef-All-Rights-Reserved' 'Apache-2.0' 'OFL-1.1')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon-x11' 'fontconfig' 'wayland'
         'vulkan-icd-loader' 'xdg-utils' 'ca-certificates')
optdepends=('noto-fonts-emoji: emoji in artist biographies')
provides=("spotvoreny=$pkgver")
conflicts=('spotvoreny')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/spotvoreny-$pkgver-x86_64.tar.gz")
sha256sums=('ac9182708a1a52840bc957fa1195737ee1b4a7cf9804f5c2a7d4636e7ecacec6')

package() {
    cp -r "spotvoreny-$pkgver-x86_64/usr" "$pkgdir/"
}
