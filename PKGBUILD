pkgname=zap-glass-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Native zap.stream client built from glass_bench parts'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/zap-glass'
license=('MIT' 'LGPL-2.1-or-later' 'BSD-2-Clause')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'gnutls' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland' 'xz' 'zlib')
optdepends=('libva: hardware video decoding'
            'org.freedesktop.secrets: keep the sign in'
            'xdg-desktop-portal: file picker')
provides=('zap-glass')
conflicts=('zap-glass')
options=('!debug')
_asset=zap-glass-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/zap-glass/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/zap-glass/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('e2ffca464a20cfaebca110ffabe542cc18b0b44af186229df49374fdc5797a0c')
sha256sums_aarch64=('6a5a53b65d145eade3691228316e928dabcc6f412690a909c055b76bdd81c18a')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 zap-glass "$pkgdir/usr/bin/zap-glass"
    install -dm755 "$pkgdir/usr/lib/zap-glass"
    install -m644 lib/* "$pkgdir/usr/lib/zap-glass/"
    install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
    install -m644 LICENSE COPYING.LGPLv2.1 THIRD_PARTY_LICENSES CONFIGURE_LINE.txt SOURCE_URL.txt licenses/* "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/zap-glass/README.md"
    install -Dm644 zap-glass.desktop "$pkgdir/usr/share/applications/zap-glass.desktop"
    install -Dm644 zap-glass.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/zap-glass.png"
}
