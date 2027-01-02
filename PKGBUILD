# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=vsection-bin
pkgver=0.0.5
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
sha256sums_x86_64=('8358e057b1096f458cf404ca384f7a0c5b6eaebc9920f1fa2fd043a72e77b462')
sha256sums_aarch64=('8ca5baaac83decba3dce44d27d4af8060bf2289e38bf456492b266bbc278b2db')

package() {
  install -Dm755 "$srcdir/vsection" "$pkgdir/usr/bin/vsection"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
