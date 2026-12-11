# Maintainer: Mohammadreza Khani
# This PKGBUILD is updated by CI on tagged releases (see packaging/arch/publish-aur.sh).
# Hand-edits are fine but will be overwritten on the next tagged release.

pkgname=pareto-ai-desktop-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Pareto AI: local AI model router with a spend and quality console (desktop app with system tray and gateway, prebuilt)"
arch=('x86_64')
url="https://github.com/mohamadkhani/pareto-ai"
license=('MIT')
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'libayatana-appindicator'
  'hicolor-icon-theme'
)
provides=('pareto-ai-desktop')
# The desktop bundles its own gateway copy, so the lighter server-only
# family cannot be co-installed (install one family at a time).
conflicts=('pareto-ai-desktop' 'pareto-ai' 'pareto-ai-bin')
source_x86_64=("https://github.com/mohamadkhani/pareto-ai/releases/download/v${pkgver}/pareto-ai-desktop-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
# Checksum is injected by CI from the built release tarball (real b2sum, not SKIP).
b2sums_x86_64=('7a8f7e6d5050a8d8c8bf44cfd614b5e873b2fb778f372e0d34fbe83a45db53be8a8bdd74686a1ddd22fe25b80bb8173d5cc70198666e05efe1d8f20f7238cf7d')

package() {
  install -Dm755 "$srcdir/pareto-desktop" \
    "$pkgdir/usr/bin/pareto-desktop"

  # The shell finds the sidecar in ../lib/pareto-desktop/ next to /usr/bin
  # (see sidecar_path() in desktop/src/main.rs).
  install -Dm755 "$srcdir/pareto-gateway" \
    "$pkgdir/usr/lib/pareto-desktop/pareto-gateway"
  # ...and the same binary is on PATH, so the gateway can also run headless.
  ln -s ../lib/pareto-desktop/pareto-gateway "$pkgdir/usr/bin/pareto-gateway"

  # Daemon for the gateway copy: systemctl enable --now pareto-gateway
  install -Dm644 "$srcdir/pareto-gateway.service" \
    "$pkgdir/usr/lib/systemd/system/pareto-gateway.service"
  install -Dm644 "$srcdir/pareto-gateway.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/pareto-gateway.conf"
  install -Dm644 "$srcdir/pareto-gateway.conf" \
    "$pkgdir/etc/pareto-gateway.conf"

  install -Dm644 "$srcdir/pareto-ai.desktop" \
    "$pkgdir/usr/share/applications/pareto-ai.desktop"
  install -Dm644 "$srcdir/pareto-ai.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/pareto-ai.png"

  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
