# Maintainer: ftk

_pkgname='mycoria'
pkgname="${_pkgname}-bin"
pkgver=0.5.8
pkgrel=1
pkgdesc="Open and secure overlay network that connects all participants"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/mycoria/mycoria"
license=('BSD-3-Clause')
depends=()
provides=(${_pkgname})
conflicts=(${_pkgname})
source=("${url}/raw/refs/tags/v${pkgver}/packaging/mycoria.service")
source_x86_64=("mycoria_x86_64::${url}/releases/download/v${pkgver}/mycoria_linux_amd64")
source_aarch64=("mycoria_aarch64::${url}/releases/download/v${pkgver}/mycoria_linux_arm64")
source_armv7h=("mycoria_armv7h::${url}/releases/download/v${pkgver}/mycoria_linux_armv7")
sha256sums=('42f327e34fa0dfe431f91fc3049404ed3eeee38ba62c812e588c3ec8b8627ae8')
sha256sums_x86_64=('ca3dd50c29c84e30504a263bf57b72bd846251ae69e3612875620850552155d2')
sha256sums_aarch64=('94cd85d762b3f736eb4b789c67e41b40a36c31361bc2861ffad4e5f0767dd5b3')
sha256sums_armv7h=('d8b1c81f4896b751e10318cb95a0823c5340a6118538358e35a9ce28a2866f76')
backup=('opt/mycoria/config.yaml')
install=mycoria.install


package() {
    install -Dm755 "$srcdir/mycoria_${CARCH}" "$pkgdir/opt/mycoria/mycoria"

    install -Dm644 "$srcdir/mycoria.service" "$pkgdir/usr/lib/systemd/system/mycoria.service"
}



_update_pkg() {
    curl -Ssf "${url}/releases.atom" | sed -nE 's@^.*/releases/tag/v([0-9][0-9\.]*)".*$@\1@gp' | head -n 1
}
# To update package:
# source PKGBUILD && pkgvernew=$(_update_pkg)  && [[ $pkgvernew != $pkgver ]]  && sed -i "s/^pkgver=.*/pkgver=$pkgvernew/" PKGBUILD && updpkgsums && makepkg && makepkg --printsrcinfo > .SRCINFO && git commit -m "update to ${pkgvernew}" .SRCINFO PKGBUILD
