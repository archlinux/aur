# Copyright (c) 2026 kitasa-elburakku. SPDX-License-Identifier: MIT
# Maintainer: kitasa-elburakku
#
# The source is the Sumi-eMonoNL-${pkgver}-variable.zip asset of release v${pkgver}
# of the project. To build from a local copy of that ZIP, put it next to this
# PKGBUILD or in SRCDEST: makepkg then uses it and checks it against sha256sums.
# Build it in a clean chroot or an Arch virtual machine, for example with
# devtools: pkgctl build (or extra-x86_64-build) in this directory.

pkgname=ttf-sumi-emono-nl-variable
pkgver=0.010
pkgrel=1
pkgdesc="Sumi-eMono NL, Sumi-eMono without programming ligatures (variable wght 300-700)"
arch=('any')
url="https://github.com/kitasael-burakku/Sumi-eMono"
license=('OFL-1.1-RFN' 'MIT')
provides=('sumi-emono-font')
conflicts=('ttf-sumi-emono-nl')
source=("$url/releases/download/v$pkgver/Sumi-eMonoNL-$pkgver-variable.zip")
sha256sums=('5631d8c447fdc3a8b58cd9c980fe445f1a43dbe57df5fd1824c25650457f77cb')

check() {
  cd "Sumi-eMonoNL-$pkgver-variable"
  sha256sum -c SHA256SUMS
}

package() {
  cd "Sumi-eMonoNL-$pkgver-variable"
  install -Dm644 -t "$pkgdir/usr/share/fonts/TTF" fonts/*.ttf
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" OFL.txt OFL-FAQ.txt LICENSE-MIT.txt LICENSING.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md LEEME.md FONTLOG.txt
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" examples/kitty.conf \
    examples/fontconfig-sumi-emono.conf
}
