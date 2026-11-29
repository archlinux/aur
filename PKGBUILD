# Maintainer: qwlp <https://github.com/qwlp>
pkgname=jfdbg-bin
pkgver=0.1.0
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
sha256sums=('e8d17c4b6d76111f610c609bc8a6b6537497a9ab838ec7c25714df2b6d6cacd8')
source_x86_64=("jf-${pkgver}-x86_64::$url/releases/download/v${pkgver}/jf-linux-x86_64")
sha256sums_x86_64=('aedec781279825c871db2be6b1e5f9f03364baef37431f6ec491ebeef991200a')
noextract=("jf-${pkgver}-x86_64")

package() {
  install -Dm755 "jf-${pkgver}-${CARCH}" "$pkgdir/usr/bin/jf"
  cd "jf-${pkgver}"
  install -Dm644 assets/jf.desktop "$pkgdir/usr/share/applications/jf.desktop"
  sed -i 's|Exec=jf|Exec=/usr/bin/jf|; s|TryExec=jf|TryExec=/usr/bin/jf|' \
    "$pkgdir/usr/share/applications/jf.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
  install -Dm644 licenses/RADDEBUGGER-LICENSE "$pkgdir/usr/share/licenses/$pkgname/RADDEBUGGER-LICENSE"
  install -Dm644 vendor/xattr/LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/XATTR-LICENSE-APACHE"
  install -Dm644 vendor/xattr/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/XATTR-LICENSE-MIT"
}
