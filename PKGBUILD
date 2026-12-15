# Maintainer: czyt <czytcn@gmail.com>

pkgname=subrosa-bin
pkgver=0.2.0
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
sha256sums_x86_64=('d9152fc79c66163e109b716ae53f7a7c6f5ddd40cddba7931e923feee6076105')
sha256sums_aarch64=('5f31d7e054a67ff877918fc5a36dcea26648818a2b534a5d2371fe19285e052a')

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
