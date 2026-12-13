# Maintainer: ftk

_pkgname='usque'
pkgname="${_pkgname}-bin"
pkgver=4.3.0
pkgrel=1
pkgdesc="Open-source reimplementation of the Cloudflare WARP client's MASQUE protocol"
arch=('x86_64' 'aarch64' 'armv7h' 'mips64' 'mips64el')
url="https://github.com/Diniboy1123/usque"
license=('MIT')
depends=()
provides=(${_pkgname})
conflicts=(${_pkgname})
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_amd64.zip")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.zip")
source_armv7h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_armv7.zip")
source_mips64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mips64.zip")
source_mips64el=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_mips64le.zip")
sha256sums_x86_64=('e6e106a5dbf65d21c6eb0d041567b51da697ab0f80b53bad1da282692e633a01')
sha256sums_aarch64=('9ab843a33c8ba35b298121a7aa0677a4b46fd03c6b3c442c890719a407743a8c')
sha256sums_armv7h=('2207ee2cc1706a3bbd90fcdb6fefeb79598d19ee57225c24dcc9105572ae92a2')
sha256sums_mips64=('dac5e33156c83b98e7aa9cb85f130ffc2bebd79d77a1613e675bce538cdf3a98')
sha256sums_mips64el=('920cda89d1ec9219b2478af8387a616a545fe0135ff0a144122c0fb516605e07')


package() {
    install -Dm755 "$srcdir/${_pkgname}" "$pkgdir/usr/bin/${_pkgname}"
}

_update_pkg() {
    curl -Ssf "${url}/releases.atom" | sed -nE 's@^.*/releases/tag/v([0-9][0-9\.]*)".*$@\1@gp' | head -n 1
}
# To update package:
# source PKGBUILD && pkgvernew=$(_update_pkg)  && [[ $pkgvernew != $pkgver ]]  && sed -i "s/^pkgver=.*/pkgver=$pkgvernew/" PKGBUILD && updpkgsums && makepkg && makepkg --printsrcinfo > .SRCINFO && git commit -m "update to ${pkgvernew}" .SRCINFO PKGBUILD
