# Maintainer: Kovács Bálint-Hunor <kovacsbalinthunor@protonmail.com>
pkgname=nodash-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="A modern terminal-based project launcher and manager for nvm node projects written in Blood"
arch=('x86_64')
url="https://github.com/MemerGamer/nodash"
license=('MIT')
depends=('glibc>=2.34')
provides=('nodash')
conflicts=('nodash')
options=('!strip') # keep the program exactly as released
source=("https://github.com/MemerGamer/nodash/releases/download/v$pkgver/nodash-linux-v$pkgver")
sha256sums=('06eb27da7f0e95faca440626b4190ef1cffaaaf8dc25b52b93917560eee4c748')

package() {
    install -Dm755 "nodash-linux-v$pkgver" "$pkgdir/usr/bin/nodash"
}
