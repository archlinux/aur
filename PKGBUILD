# Maintainer: Cocoa <cocoa@amase.cc>
# Contributor: Flarial <https://github.com/flarialmc>

pkgname=flarial-launcher-bin
pkgver=1.0.0
pkgrel=3
pkgdesc='Unofficial community package for Flarial Launcher for Linux (bootstrap; installs and self-updates per user)'
arch=(x86_64)
url='https://github.com/AmaseCocoa/flarial-aur'
license=(GPL-3.0-only)
depends=(python zstd openssl vulkan-icd-loader tar gzip curl xorg-xprop util-linux coreutils bash xdg-utils)
optdepends=('libsecret: store login tokens in the system keyring'
            'vulkan-tools: diagnostics')
source=(flarial-launcher
        flarial-launcher.desktop
        flarial-launcher.png
        install.sh)

package() {
  install -Dm755 flarial-launcher "$pkgdir/usr/bin/flarial-launcher"
  install -Dm755 install.sh "$pkgdir/usr/share/flarial-launcher/install.sh"
  install -Dm644 flarial-launcher.desktop "$pkgdir/usr/share/applications/flarial-launcher.desktop"
  install -Dm644 flarial-launcher.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/flarial-launcher.png"
}
sha256sums=('c2cd4bc10a667677022129f51d770f77798bb72f401e14113002208431b9529a'
            'e5afd1a9fe296b6b030879e459934fa24721e02a56b5d23948a0363ae41445e1'
            '7d485c809791ea08208a145cb745aefe42e38ddf162d29509597d497de22c9bc'
            'b17047ffd0aee31f46e6f9a1c5228270312a8b83e0ac07eafeb3df4183640284')
