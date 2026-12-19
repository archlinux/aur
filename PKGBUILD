# Maintainer: czyt <czytcn@gmail.com>

pkgname=subrosa-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Rust build and project tooling from Rebased"
arch=('x86_64' 'aarch64')
url="https://github.com/rebasedinc/subrosa"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('subrosa')
conflicts=('subrosa' 'subrosa-git')
options=('!strip' '!debug')

_releases_url="https://github.com/rebasedinc/subrosa/releases/download/subrosa-v${pkgver}"
_archive_x86_64="subrosa-x86_64-unknown-linux-gnu.tar.gz"
_archive_aarch64="subrosa-aarch64-unknown-linux-gnu.tar.gz"

source_x86_64=("subrosa-bin-${pkgver}-x86_64.tar.gz::${_releases_url}/${_archive_x86_64}")
source_aarch64=("subrosa-bin-${pkgver}-aarch64.tar.gz::${_releases_url}/${_archive_aarch64}")
sha256sums_x86_64=('8c1d34aa41d61451289e26188788dd5b929065e9d93ed0de86f057e4273e7d37')
sha256sums_aarch64=('96461f0275af143e923b8eae0a78accce0e8e53b07acda911044e7e35965062b')

package() {
    local _target
    case "$CARCH" in
        x86_64)  _target="x86_64-unknown-linux-gnu" ;;
        aarch64) _target="aarch64-unknown-linux-gnu" ;;
        *) echo "unsupported architecture: $CARCH" >&2; return 1 ;;
    esac

    install -Dm755 "${srcdir}/subrosa-${_target}/sr" "${pkgdir}/usr/bin/sr"
    install -Dm644 "${srcdir}/subrosa-${_target}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
