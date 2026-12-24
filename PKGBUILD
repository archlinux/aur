# Maintainer: Ash <xash at riseup d0t net>
# Contributor: Konstantin Rannev <konstantin d0t rannev at gmail d0t com>

pkgname=lsfg-vk-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="Lossless Scaling Frame Generation on Linux"
arch=("x86_64")
url="https://lsfg-vk.dev/"
license=('CC-BY-NC-ND-4.0')
depends=(
    'hicolor-icon-theme'
    'qt6-base'
    'qt6-declarative'
    'vulkan-icd-loader'
)
makedepends=()
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
source=("https://builds.lsfg-vk.dev/lsfg-vk-${pkgver}.tar.xz"
        "LICENSE")
sha256sums=('b406baedd07fe75ef63afea49bf884346a0c85cde3ccd87fedc5da5a91f19cba'
            '38762e3777f4ec00a6f769062a7c3f704fb78ce08303ecff88558da4c49cf9ea')
install=lsfg-vk.install
noextract=("lsfg-vk-${pkgver}.tar.xz")
options=(!strip)

package() {
    cd "$srcdir"

    # unpack the downloaded archive straight into pkgdir
    install -d "$pkgdir/usr"
    tar -xpf "lsfg-vk-${pkgver}.tar.xz" --no-same-owner --exclude='.PKGINFO' -C "$pkgdir/usr"

    # license
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
