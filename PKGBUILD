# Copyright (c) 2026 kitasa-elburakku. SPDX-License-Identifier: MIT
# Maintainer: kitasa-elburakku
#
# The source is the Sumi-eMono-${pkgver}-variable.zip asset of release v${pkgver}
# of the project. To build from a local copy of that ZIP, put it next to this
# PKGBUILD or in SRCDEST: makepkg then uses it and checks it against sha256sums.
# Build it in a clean chroot or an Arch virtual machine, for example with
# devtools: pkgctl build (or extra-x86_64-build) in this directory.

pkgname=ttf-sumi-emono-variable
pkgver=0.010
pkgrel=1
pkgdesc="Sumi-eMono, monospaced programming typeface drawn from handwriting (variable wght 300-700)"
arch=('any')
url="https://github.com/kitasael-burakku/Sumi-eMono"
license=('OFL-1.1-RFN' 'MIT')
provides=('sumi-emono-font')
conflicts=('ttf-sumi-emono')
source=("$url/releases/download/v$pkgver/Sumi-eMono-$pkgver-variable.zip")
sha256sums=('29a0c50f6adce6c2027e6ce859320176a74d22293ebe21f2b12623e997836d65')

check() {
  cd "Sumi-eMono-$pkgver-variable"
  sha256sum -c SHA256SUMS
}

package() {
  cd "Sumi-eMono-$pkgver-variable"
  install -Dm644 -t "$pkgdir/usr/share/fonts/TTF" fonts/*.ttf
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" OFL.txt OFL-FAQ.txt LICENSE-MIT.txt LICENSING.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md LEEME.md FONTLOG.txt
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" examples/kitty.conf \
    examples/fontconfig-sumi-emono.conf
}
