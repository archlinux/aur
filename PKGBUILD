# Maintainer: ftk

_pkgname='mycoria'
pkgname="${_pkgname}-bin"
pkgver=0.6.0
pkgrel=1
pkgdesc="Open and secure overlay network that connects all participants"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/mycoria/mycoria"
license=('BSD-3-Clause')
depends=()
provides=(${_pkgname})
conflicts=(${_pkgname})
source=("${url}/raw/refs/tags/v${pkgver}/packaging/mycoria.service")
source_x86_64=("mycoria_${pkgver}_x86_64::${url}/releases/download/v${pkgver}/mycoria_linux_amd64")
source_aarch64=("mycoria_${pkgver}_aarch64::${url}/releases/download/v${pkgver}/mycoria_linux_arm64")
source_armv7h=("mycoria_${pkgver}_armv7h::${url}/releases/download/v${pkgver}/mycoria_linux_armv7")
sha256sums=('094fe074d008116e44811c59b6dbe6ff7d45374d1d0e747816cedc5b3f03f548')
sha256sums_x86_64=('33ed96e116adbc826b73e4f6e19ee80de5eb476edf43b770be674fa3f878058b')
sha256sums_aarch64=('924cf6303dd4169a7f45e63b6d9ac3b03625dc35348035eaf12ec47e06dd66ee')
sha256sums_armv7h=('1daeafe7ab2efca496ae91200641d2ed17f390a4101bff17367476a6a3afc170')
backup=('opt/mycoria/config.yaml')
install=mycoria.install


package() {
    install -dm700 "$pkgdir/opt/mycoria"
    install -Dm755 "$srcdir/mycoria_${pkgver}_${CARCH}" "$pkgdir/opt/mycoria/mycoria"
    install -Dm644 "$srcdir/mycoria.service" "$pkgdir/usr/lib/systemd/system/mycoria.service"
}



_update_pkg() {
    curl -sf "${url}/releases.atom" | grep -m1 -oP 'releases/tag/v\K\d[\d.]*'
}
# To update package:
# source PKGBUILD && pkgvernew=$(_update_pkg)  && [[ $pkgvernew != $pkgver ]]  && sed -i "s/^pkgver=.*/pkgver=$pkgvernew/" PKGBUILD && updpkgsums && makepkg && makepkg --printsrcinfo > .SRCINFO && git commit -m "update to ${pkgvernew}" .SRCINFO PKGBUILD
