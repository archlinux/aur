# Maintainer: Sergio Davies <sergio.davies@gmail.com>
# BugHex from the release's Linux archive, with its own Java runtime.

pkgname=bughex-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Hexagonal bug strategy game for two, compatible with Hive: a port of the Mzinga engine and AI (prebuilt, with its own Java runtime)"
arch=('x86_64')
url="https://github.com/sergiodavies/BugHex"
license=('GPL-3.0-or-later' 'MIT' 'Apache-2.0' 'GPL-2.0-only WITH Classpath-exception-2.0')
depends=('hicolor-icon-theme' 'alsa-lib' 'fontconfig' 'freetype2' 'libglvnd' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst')
provides=('bughex')
conflicts=('bughex')
options=('!strip' '!debug') # the bundled Java runtime and libraries are kept as built
source=("BugHex-$pkgver-linux-x64.tar.gz::$url/releases/download/v$pkgver/BugHex-$pkgver-linux-x64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/sergiodavies/BugHex/v$pkgver/LICENSE"
        "NOTICE-$pkgver.md::https://raw.githubusercontent.com/sergiodavies/BugHex/v$pkgver/NOTICE.md"
        "bughex.desktop")
sha256sums=('d255f8cb374cb441d716ef460d3b9dce3b2ca823d432f254f8e51cb71a81a4d1'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '245c290ac024a0e56a6d9bb7d9651e4a1e698d356c3460697be1fe28167662eb'
            '0e3912d301864ce83acfbc1ab8c32bb342e016467af9ebcc3722aade6e391d37')

package() {
  install -d "$pkgdir/opt"
  cp -a "$srcdir/BugHex" "$pkgdir/opt/bughex"
  install -d "$pkgdir/usr/bin"
  ln -s /opt/bughex/bin/BugHex "$pkgdir/usr/bin/bughex"
  install -Dm644 "$srcdir/bughex.desktop" "$pkgdir/usr/share/applications/bughex.desktop"
  install -Dm644 "$srcdir/BugHex/lib/BugHex.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/bughex.png"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/NOTICE-$pkgver.md" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
}
