# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-setup binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-setup-bin
_app=soroi-setup
pkgver=0.6.0
pkgrel=1
pkgdesc="First-run setup for Soroi Desktop: installs the apps, writes the Hyprland autostart and binds, and sets one theme (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('paru: install the apps from the AUR'
            'yay: install the apps from the AUR'
            'hyprland: autostart, binds and window rules')
provides=('soroi-setup')
conflicts=('soroi-setup')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('79e5419363440009ece9114eac19366a24934d767840301e3a15f68df2da0e9d')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-setup "$pkgdir/usr/bin/soroi-setup"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
