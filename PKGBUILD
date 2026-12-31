# Maintainer: n0yd <deehark87 at gmail dot com>


pkgname=gt3-revisited-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Open reimplementation of the Gran Turismo 3 A-Spec engine"
arch=('x86_64')
url="https://github.com/matt-pulsipher/GT3-revisited"
license=('MIT')
depends=('glibc' 'gcc-libs' 'curl' 'zlib' 'hicolor-icon-theme')
optdepends=(
  'vulkan-icd-loader: Vulkan renderer support'
  'mesa: OpenGL ES and Mesa Vulkan drivers'
)
provides=('gt3-revisited')
conflicts=('gt3-revisited')
source=("$url/releases/download/v${pkgver}/gt3r-linux-$CARCH.tar.gz")
sha256sums=('18f197a54a466c1cc78bcfd59cc76494f758ecb150650eed01ad16abf4b8dbc5')

package() {
  cd "$srcdir/gt3r-v${pkgver}-linux-$CARCH"

  # Main executables
  install -Dm755 bin/gt3r \
    "$pkgdir/opt/gt3-revisited/bin/gt3r"

  install -Dm755 bin/gt3tool \
    "$pkgdir/opt/gt3-revisited/bin/gt3tool"

  # Command-line launchers
  install -d "$pkgdir/usr/bin"

  ln -s /opt/gt3-revisited/bin/gt3r \
    "$pkgdir/usr/bin/gt3r"

  ln -s /opt/gt3-revisited/bin/gt3tool \
    "$pkgdir/usr/bin/gt3tool"

  # Desktop entry
  install -Dm644 share/applications/gt3r.desktop \
    "$pkgdir/usr/share/applications/gt3r.desktop"

  # Application icon
  install -Dm644 share/icons/hicolor/1024x1024/apps/gt3r.png \
  "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/gt3r.png"

  # Documentation
  install -Dm644 share/doc/gt3r/README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"

  install -Dm644 share/doc/gt3r/THIRD-PARTY-NOTICES.md \
    "$pkgdir/usr/share/doc/$pkgname/THIRD-PARTY-NOTICES.md"

  install -Dm644 share/doc/gt3r/Barlow-OFL.txt \
    "$pkgdir/usr/share/doc/$pkgname/Barlow-OFL.txt"

  install -Dm644 share/doc/gt3r/PromptFont-OFL.txt \
    "$pkgdir/usr/share/doc/$pkgname/PromptFont-OFL.txt"

  # License
  install -Dm644 share/doc/gt3r/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
