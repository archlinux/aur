# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=vsection-bin
pkgver=0.0.3
pkgrel=1
pkgdesc="Reproducible, zero-Nix, rootless Linux FHS workspaces for coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/cinderflaer/Vsection"
license=('MIT')
depends=('glibc' 'curl')
optdepends=(
  'git: --clone and --worktree git workspace workflows'
  'xz: legacy .nar.xz archive decompression fallback'
  'systemd: cgroups v2 limits scopes and optional nspawn backend'
  'qemu-base: optional KVM microVM backend'
  'virtiofsd: shared filesystem for optional KVM microVM backend'
)
provides=('vsection')
conflicts=('vsection')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::${url}/releases/download/v${pkgver}/vsection-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::${url}/releases/download/v${pkgver}/vsection-v${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('de999947d4d23e6e9856ae50b24d7fef4ac486b558ebb69490fad0565973b385')
sha256sums_aarch64=('bab6a5ee111ed32af1925f5b84698743742d19094528d8050565f3e6b10c4ff3')

package() {
  install -Dm755 "$srcdir/vsection" "$pkgdir/usr/bin/vsection"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
