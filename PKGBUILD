# Copyright (c) 2026 kitasa-elburakku. SPDX-License-Identifier: MIT
# Maintainer: kitasa-elburakku
#
# The source is the Sumi-eMono-${pkgver}-static.zip asset of release v${pkgver}
# of the project. To build from a local copy of that ZIP, put it next to this
# PKGBUILD or in SRCDEST: makepkg then uses it and checks it against sha256sums.
# Build it in a clean chroot or an Arch virtual machine, for example with
# devtools: pkgctl build (or extra-x86_64-build) in this directory.

pkgname=ttf-sumi-emono
pkgver=0.010
pkgrel=1
pkgdesc="Sumi-eMono, monospaced programming typeface drawn from handwriting (five static weights)"
arch=('any')
url="https://github.com/kitasael-burakku/Sumi-eMono"
license=('OFL-1.1-RFN' 'MIT')
provides=('sumi-emono-font')
conflicts=('ttf-sumi-emono-variable')
source=("$url/releases/download/v$pkgver/Sumi-eMono-$pkgver-static.zip")
sha256sums=('52a1909cbd174c7fc0cc251799ce4c9e97e38666c490fb735645fa947e60594e')

check() {
  cd "Sumi-eMono-$pkgver-static"
  sha256sum -c SHA256SUMS
}

package() {
  cd "Sumi-eMono-$pkgver-static"
  install -Dm644 -t "$pkgdir/usr/share/fonts/TTF" fonts/*.ttf
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" OFL.txt OFL-FAQ.txt LICENSE-MIT.txt LICENSING.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md LEEME.md FONTLOG.txt
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" examples/kitty.conf \
    examples/fontconfig-sumi-emono.conf
}
