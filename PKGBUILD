# Maintainer: denisotree <denisotree@users.noreply.github.com>
# AUR package: rowq-bin  (pre-built binary — no Rust toolchain required)
# AUR page: https://aur.archlinux.org/packages/rowq-bin

pkgname=rowq-bin
pkgver=1.0.4
pkgrel=1
pkgdesc="Query rows in tables, documents and databases from the terminal (pre-built binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/denisotree/rowq"
license=('Apache-2.0')
depends=()
provides=('rowq')
conflicts=('rowq')

_base_url="https://github.com/denisotree/rowq/releases/download/v${pkgver}"

source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::${_base_url}/rowq-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::${_base_url}/rowq-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=('cef903a841280c232f18e5531661749baef8cd93ab189078903da2572c3835cb')
sha256sums_aarch64=('a2d24f97e336b8acfd22bd1a28ceb56a8405960c9bcb9a9e3a259e13cf0d5bd9')

package() {
    local _src_dir="rowq-v${pkgver}-${CARCH}-unknown-linux-gnu"
    if [[ "$CARCH" == "x86_64" ]]; then
        _src_dir="rowq-v${pkgver}-x86_64-unknown-linux-gnu"
    else
        _src_dir="rowq-v${pkgver}-aarch64-unknown-linux-gnu"
    fi

    install -Dm755 "${_src_dir}/rowq" "$pkgdir/usr/bin/rowq"
    install -Dm644 "${_src_dir}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
