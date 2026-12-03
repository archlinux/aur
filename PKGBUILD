# Maintainer: DeepChirp <deepchirp@archlinuxcn.org>
# Contributor: Damglador <vse.stopchanskyi@gmail.com>
# Modified from <https://aur.archlinux.org/packages/vscodium-xdg-dir-patch>, which released under the GPL-3.0-only license.
pkgname=code-xdg-dir-patch
pkgver=1.0.1
pkgrel=2
pkgdesc="Patch for Code to store data in ~/.local/share/"
arch=(any)
license=('GPL-3.0-only')
depends=(
    code
    bash
)
install=post.install
source=(
    code-xdg-dir-patch.sh
    code-xdg-dir-patch.hook
)
sha256sums=(
    '80db40df4c27dbd927b0a616a80aca7cc5a55f9901a9a76c0c47f33995e97886'
    '91144ebc95ea9e767b3a08ac1b66e7bd36c7c9a310fcd13e104f9ac8050e4165'
)

package() {
    install -Dm 644 code-xdg-dir-patch.hook \
        "$pkgdir/usr/share/libalpm/hooks/code-xdg-dir-patch.hook"
    install -Dm 755 code-xdg-dir-patch.sh \
        "$pkgdir"/usr/bin/code-xdg-dir-patch
}
