# Maintainer: knysfh <knysfh at gmail dot com>

pkgname=verge-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Desktop proxy client with Mihomo and Verge Tap'
arch=('x86_64' 'aarch64')
url='https://github.com/zzzgydi/verge'
license=('GPL-3.0-or-later')
depends=('fontconfig' 'glibc>=2.39' 'hicolor-icon-theme' 'libgcc' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('libnotify: desktop notifications via notify-send'
            'polkit: install the privileged helper for TUN mode'
            'xdg-utils: open external links')
provides=("verge=$pkgver")
conflicts=('verge')
# The bundled helper and Mihomo are verified against their original hashes.
options=('!strip' '!debug')

_release="$url/releases/download/v$pkgver"
source_x86_64=("verge-$pkgver-x86_64.tar.zst::$_release/Verge-linux-x86_64.pkg.tar.zst")
source_aarch64=("verge-$pkgver-aarch64.tar.zst::$_release/Verge-linux-arm64.pkg.tar.zst")
sha256sums_x86_64=('baf776f63528d5945252bb0b54b901e686ed730279c93fa6dc3665269538cf48')
sha256sums_aarch64=('5daee14d72d19a97b7b5f203939b02f304e7fcf887fe2bc7b36528f81ebc5acf')

package() {
    # Keep the helper, engines and .verge-package next to the executable.
    install -d "$pkgdir/usr/"{bin,lib,share/licenses/"$pkgname"}
    cp -r opt/Verge "$pkgdir/usr/lib/verge"
    ln -s ../lib/verge/verge-gpui "$pkgdir/usr/bin/verge"
    ln -s /usr/lib/verge/{LICENSE,THIRD_PARTY_NOTICES.md} "$pkgdir/usr/share/licenses/$pkgname/"

    local desktop=usr/share/applications/com.zzzgydi.verge.desktop
    install -Dm644 "$desktop" "$pkgdir/$desktop"
    sed -i 's|^Exec=/opt/Verge/|Exec=/usr/lib/verge/|' "$pkgdir/$desktop"
    install -Dm644 opt/Verge/verge.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/verge.svg"
}
