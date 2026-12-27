# Maintainer: Kenneth Shaw <kenshaw at gmail dot com>

# This file is contrib/aur/usql-bin/PKGBUILD of xo/usql. The workflow aur.yml
# publishes it, so do not change it in the AUR.

pkgname=usql-bin
pkgver=0.22.2
pkgrel=1
pkgdesc='A universal command-line interface for SQL databases'
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://usql.app"
_repo="https://github.com/xo/usql"
license=(MIT)
depends=('glibc' 'libgcc' 'libstdc++')
optdepends=('unixodbc: open databases through ODBC')
provides=(usql)
conflicts=(usql)

source=("$pkgname-$pkgver-README.md::https://raw.githubusercontent.com/xo/usql/refs/tags/v$pkgver/README.md")
source_x86_64=("$_repo/releases/download/v$pkgver/usql-$pkgver-linux-amd64.tar.bz2")
source_armv6h=("$_repo/releases/download/v$pkgver/usql-$pkgver-linux-arm.tar.bz2")
source_armv7h=("$_repo/releases/download/v$pkgver/usql-$pkgver-linux-arm.tar.bz2")
source_aarch64=("$_repo/releases/download/v$pkgver/usql-$pkgver-linux-arm64.tar.bz2")

sha256sums=('57b4d79b743284fd11b49ef693991b0287d13a36e318901d79c325382ebbab2a')
sha256sums_x86_64=('85e6c299ef2f5e26265a4633efe837d3b815d45548b26818051b1eee028d2bbe')
sha256sums_armv6h=('aeee866ed22d32959b3aef94d7351cb5869eda3260a4623e2e94b80f291721ff')
sha256sums_armv7h=('aeee866ed22d32959b3aef94d7351cb5869eda3260a4623e2e94b80f291721ff')
sha256sums_aarch64=('b7c30f7c046237935077020ea09b6b596a49f0ee44e48fc6e41e56245eaff115')

check() {
    ./usql --version
}

package() {
    install -Dm755 usql -t "$pkgdir/usr/bin"
    install -Dm644 "$pkgname-$pkgver-README.md" -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 usql.1 usql-commands.1 -t "$pkgdir/usr/share/man/man1"
    install -Dm644 usqlrc.5 -t "$pkgdir/usr/share/man/man5"

    # Generate and install shell completions
    install -dm755 "${pkgdir}/usr/share/bash-completion/completions"
    install -dm755 "${pkgdir}/usr/share/zsh/site-functions"
    install -dm755 "${pkgdir}/usr/share/fish/vendor_completions.d"

    "${pkgdir}/usr/bin/usql" --completion-script-bash > "${pkgdir}/usr/share/bash-completion/completions/usql"
    "${pkgdir}/usr/bin/usql" --completion-script-zsh > "${pkgdir}/usr/share/zsh/site-functions/_usql"
    "${pkgdir}/usr/bin/usql" --completion-script-fish > "${pkgdir}/usr/share/fish/vendor_completions.d/usql.fish"
}
