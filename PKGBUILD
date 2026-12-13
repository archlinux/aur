# Maintainer: danalec
pkgname=rgx-ripgrep-compat
pkgver=0.3.2
pkgrel=1
pkgdesc="Drop-in ripgrep compatibility shim: symlinks /usr/bin/rg to rgx and satisfies ripgrep dependencies"
arch=('any')
url="https://github.com/danalec/rgx"
license=('Apache-2.0')
depends=('rgx')
provides=('ripgrep')
conflicts=('ripgrep')

package() {
    install -dm755 "${pkgdir}/usr/bin"
    ln -s rgx "${pkgdir}/usr/bin/rg"
}
