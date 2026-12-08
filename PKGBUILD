# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=retoc-bin
pkgver=0.1.5
pkgrel=1
pkgdesc="Convert Unreal Engine IoStore (.utoc/.ucas) containers to/from legacy .pak format"
arch=('x86_64' 'aarch64')
url="https://github.com/trumank/retoc"
license=('MIT')
depends=('gcc-libs' 'zlib')
provides=('retoc')
conflicts=('retoc')
# Upstream ships this binary with full DWARF and symbol tables — 92 MB of the 95 MB
# the tarball unpacks to — so makepkg's strip takes it to 6.8 MB with byte-identical
# `--version` output. Only the debug split package is unwanted here.
options=('!debug')

_repo=trumank/retoc

source_x86_64=("retoc-${pkgver}-x86_64.tar.xz::${url}/releases/download/v${pkgver}/retoc_cli-x86_64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('3c309a4aea0c6d0a5c6ee31b1d1b32768eb86ac67e3a1890d677eabe6ce26b36')
source_aarch64=("retoc-${pkgver}-aarch64.tar.xz::${url}/releases/download/v${pkgver}/retoc_cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_aarch64=('a2dfe8e8f89963953c8e71fe54fda8871a994150ed6ebf5e3496fd663aaddda4')

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    local dir="retoc_cli-${CARCH}-unknown-linux-gnu"
    install -Dm755 "${dir}/retoc" "${pkgdir}/usr/bin/retoc"
    install -Dm644 "${dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
