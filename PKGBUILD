# Maintainer: KafCoppelia <k740677208@gmail.com>
# SPDX-License-Identifier: 0BSD

pkgname=yumebox-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Desktop proxy client powered by Mihomo'
arch=('x86_64' 'aarch64')
url='https://github.com/YumeYucca/YumeBox'
license=('AGPL-3.0-only')
depends=('glibc' 'gtk4>=1:4.14' 'libgcc')
optdepends=(
    'polkit: authorize privileged kernel service installation'
    'kconfig: read and write KDE Plasma 6 proxy settings'
    'libsecret: store AGE keys for encrypted profiles in the system keyring'
)
provides=("yumebox=$pkgver")
conflicts=('yumebox')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/YumeBox-linux-amd64-v$pkgver.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/YumeBox-linux-arm64-v$pkgver.tar.gz")
sha256sums_x86_64=('78aff4564cd7d49a2f49d0b5de35f04b436d525d74c399be7fe860e7dc3ef7a2')
sha256sums_aarch64=('03a9ea7db0a0db16537555da7104fd187635dc9d740a5058c5b9cc1c6709fbac')

package() {
    local app="$pkgdir/usr/lib/yumebox"
    cd "$srcdir"

    install -Dm755 -t "$app" yumebox mihomo-alpha override profile-yaml
    install -Dm644 -t "$app/geo" geo/*
    install -Dm644 -t "$app/overrides/builtin" overrides/builtin/*
    install -Dm644 -t "$app/licenses" licenses/*.txt
    install -Dm644 LICENSE "$app/LICENSE"

    install -d "$pkgdir/usr/bin"
    ln -s ../lib/yumebox/yumebox "$pkgdir/usr/bin/yumebox"

    install -Dm644 yumebox.desktop "$pkgdir/usr/share/applications/yumebox.desktop"
    install -Dm644 yumebox.png "$pkgdir/usr/share/pixmaps/yumebox.png"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE licenses/*.txt
}
