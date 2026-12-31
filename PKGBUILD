pkgname=zap-glass-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Native zap.stream client built from glasswork parts'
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
sha256sums_x86_64=('be683833dc213a946ac21ddacbc5be76b2a0bcdba67dc77fc4769b37619023a4')
sha256sums_aarch64=('c2f08b12a28ab78dd2bf3ea98d82392d10d8f92c5424c54ce9161887785d3e6e')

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
