# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=vsection-bin
pkgver=0.0.4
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
sha256sums_x86_64=('cc8e856497a9bdc8c4fbf0f6430dc85886bf72bdabfc9246e3749825d7287738')
sha256sums_aarch64=('7544615ce9e0c982c54207d72b85aa438d2d7b70d997b333a0b53ac704e2c371')

package() {
  install -Dm755 "$srcdir/vsection" "$pkgdir/usr/bin/vsection"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
