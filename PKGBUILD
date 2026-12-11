# Maintainer: Mohammadreza Khani
# This PKGBUILD is updated by CI on tagged releases (see packaging/arch/publish-aur.sh).
# Hand-edits are fine but will be overwritten on the next tagged release.

pkgname=pareto-ai-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Pareto AI: local AI model router with a spend and quality console (headless server, prebuilt)"
arch=('x86_64')
url="https://github.com/mohamadkhani/pareto-ai"
license=('MIT')
depends=(
  'glibc'
  'gcc-libs'
)
provides=('pareto-ai')
# The desktop family bundles its own gateway copy, so the two families cannot
# be co-installed (install one at a time).
conflicts=('pareto-ai' 'pareto-ai-desktop' 'pareto-ai-desktop-bin')
source_x86_64=("https://github.com/mohamadkhani/pareto-ai/releases/download/v${pkgver}/pareto-ai-${pkgver}-linux-x86_64.tar.gz")
# Checksum is injected by CI from the built release tarball (real b2sum, not SKIP).
b2sums_x86_64=('ee7e4d37627f2cd02fd563897df332c29c790186a7d01f5a37ce9c74e25063e3614e379c01320c0a9ea0a1832bd0ddc5bb63e436eed3b038906d19eaa9c63c4a')

package() {
  cd "$srcdir/pareto-ai-${pkgver}-linux-x86_64"

  install -Dm755 pareto-gateway \
    "$pkgdir/usr/bin/pareto-gateway"

  # Daemon: systemctl enable --now pareto-gateway
  install -Dm644 pareto-gateway.service \
    "$pkgdir/usr/lib/systemd/system/pareto-gateway.service"
  install -Dm644 pareto-gateway.sysusers \
    "$pkgdir/usr/lib/sysusers.d/pareto-gateway.conf"
  install -Dm644 pareto-gateway.conf \
    "$pkgdir/etc/pareto-gateway.conf"

  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
