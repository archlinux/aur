# Maintainer: Jean-Charles Quillet <jeancharles.quillet@gmail.com>
pkgname=htagcli-bin
pkgver=0.1.3.0
pkgrel=1
pkgdesc="Command-line tool for viewing and editing tags in audio files"
arch=('x86_64')
url="https://github.com/jecaro/htagcli"
license=('MIT')
provides=('htagcli')
conflicts=('htagcli')
options=('!debug')
source=("htagcli-${pkgver}.tar.gz::https://github.com/jecaro/htagcli/releases/download/v${pkgver}/htagcli.tar.gz"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/jecaro/htagcli/v${pkgver}/LICENSE")
sha256sums=('fb21cd7050dc7ecadac456d1eb7843fd458f3a1a199f9293a8e3d850aca03273'
            'e0166f3a4153c130c3bb14b1c9b1cbf4f2cc77bad66d4c01c4d426884c07900d')

package() {
    install -Dm755 htagcli "${pkgdir}/usr/bin/htagcli"
    install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    ./htagcli --bash-completion-script htagcli \
        | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/htagcli"
    ./htagcli --zsh-completion-script htagcli \
        | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_htagcli"
    ./htagcli --fish-completion-script htagcli \
        | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/htagcli.fish"
}
