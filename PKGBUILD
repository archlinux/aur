# Maintainer: qwlp <https://github.com/qwlp>
pkgname=jfdbg-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Rust/GPUI Java debugger with JDI backend, bytecode disassembly, and native JIT inspection (prebuilt binary)'
arch=('x86_64')
url='https://github.com/qwlp/jf'
license=('Apache-2.0' 'MIT')
depends=('glibc' 'gcc-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'vulkan-icd-loader' 'fontconfig')
optdepends=(
  'java-environment: JDK 17+ for Java debugging (JDK 24+ for native JIT mode)'
  'gcc: C compiler for building the native JIT JVMTI agent'
  'xdg-desktop-portal: desktop file chooser integration'
)
provides=("jfdbg=$pkgver")
conflicts=('jfdbg' 'jf')
options=('!strip' '!debug')
source=("jf-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('07f684e57f0b665e2409300b442b29b866ae4e7cf61d31f1d2cba86ea9ab2fdf')
source_x86_64=("jf-${pkgver}-x86_64::$url/releases/download/v${pkgver}/jf-linux-x86_64")
sha256sums_x86_64=('aabb5c5e14fbb331852859539ccdbbb160e0bc495d9809e46c1429b8707eb975')
noextract=("jf-${pkgver}-x86_64")

package() {
  install -Dm755 "jf-${pkgver}-${CARCH}" "$pkgdir/usr/bin/jf"
  cd "jf-${pkgver}"
  install -Dm644 assets/jf.desktop "$pkgdir/usr/share/applications/jf.desktop"
  sed -i 's|Exec=jf|Exec=/usr/bin/jf %f|; s|TryExec=jf|TryExec=/usr/bin/jf|' \
    "$pkgdir/usr/share/applications/jf.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
  install -Dm644 licenses/RADDEBUGGER-LICENSE "$pkgdir/usr/share/licenses/$pkgname/RADDEBUGGER-LICENSE"
  install -Dm644 vendor/xattr/LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/XATTR-LICENSE-APACHE"
  install -Dm644 vendor/xattr/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/XATTR-LICENSE-MIT"
}
