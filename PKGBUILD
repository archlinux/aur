# -----------------------------------------------------------------------------
# TEMPLATE — DO NOT PUBLISH AS-IS.
#
# pkgver and the sha256sums* arrays below are placeholders. At release time
# .github/workflows/release.yml rewrites them with sed (pkgver from the tag,
# checksums from the freshly built release assets) before pushing to the AUR.
# pkgver=0.0.0 is deliberate, to make the template nature obvious.
# -----------------------------------------------------------------------------
# Maintainer: Ning Sun <n@sunng.info>
pkgname=tapgres-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Passively tap a local PostgreSQL port and decode its wire traffic to stdout"
arch=('x86_64' 'aarch64')
url="https://github.com/sunng87/tapgres"
provides=('tapgres')
conflicts=('tapgres')
license=('MIT')
depends=('glibc' 'gcc-libs' 'libpcap')
makedepends=('patchelf')
# The manpage is a shared (arch-independent) source; the prebuilt binary is
# arch-specific. The release publishes tapgres-linux-x86_64 (nix-built) and
# tapgres-linux-aarch64 (plain cargo build on GitHub's arm64 runner).
source=("tapgres-$pkgver.1.gz::https://github.com/sunng87/tapgres/releases/download/v${pkgver}/tapgres.1.gz")
source_x86_64=("$pkgname-$pkgver::https://github.com/sunng87/tapgres/releases/download/v${pkgver}/tapgres-linux-x86_64")
source_aarch64=("$pkgname-$pkgver::https://github.com/sunng87/tapgres/releases/download/v${pkgver}/tapgres-linux-aarch64")
sha256sums=('a7329727e4bbfe6997b51e3b4d7957615b0f32348592d6244a513280a079990e')
sha256sums_x86_64=('8994853cb2883dfdc309ca979c3840f05a4b844fe3d29ed7565812f368960c09')
sha256sums_aarch64=('8d2e508c90392142d29c1417cdb2f15ed363b037c21f054e1b642ac60012e23c')

package() {
  if [[ $CARCH == x86_64 ]]; then
    # The x86_64 binary is produced by `nix build`, so its ELF interpreter and
    # RUNPATH point into /nix/store. Repoint the interpreter to Arch's dynamic
    # loader and drop the nix RUNPATH so libpcap.so.1 resolves from the system
    # (/usr/lib). The aarch64 binary is a plain cargo build on a GitHub arm64
    # runner and already uses the standard interpreter and no baked RUNPATH.
    patchelf --set-interpreter /usr/lib/ld-linux-x86-64.so.2 "$srcdir/$pkgname-$pkgver"
    patchelf --remove-rpath "$srcdir/$pkgname-$pkgver"
  fi
  install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/tapgres"
  install -Dm644 "$srcdir/tapgres-$pkgver.1.gz" "$pkgdir/usr/share/man/man1/tapgres.1.gz"
}
