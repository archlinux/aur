# Maintainer: qwlp <https://github.com/qwlp>
pkgname=jfdbg-bin
pkgver=0.2.0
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
sha256sums=('317b93531d539134c5616feef2b9d51c3bf8c190d20f51c1c90dbaafd9aa5d7e')
source_x86_64=("jf-${pkgver}-x86_64::$url/releases/download/v${pkgver}/jf-linux-x86_64")
sha256sums_x86_64=('d28c0cacb6909bf43df4fe2152378bfdb6134071fb4524551a7eff21af283133')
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
