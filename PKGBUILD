# Maintainer: ChoiWheatley <chltmdgus604 at naver dot com>
pkgname=codexbar-kde
pkgver=0.1.0
pkgrel=1
_codexbar_ver=0.85.0
pkgdesc="KDE Plasma 6 (Wayland) panel widget and popup for steipete/CodexBar"
arch=('any')
url="https://github.com/ChoiWheatley/codexbar-kde"
license=('MIT')
depends=(
  'kirigami'
  'libplasma'
  'plasma-workspace'
  'plasma5support'
  'qt6-declarative'
  'qt6-svg'
  'util-linux'
)
checkdepends=('nodejs' 'python')
optdepends=(
  'codexbar-cli: official CodexBar CLI from AUR'
  'curl: required by codexbar-kde-install-upstream'
  'python: required by codexbar-kde-install-upstream'
)
install=codexbar-kde.install
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  "https://github.com/steipete/CodexBar/releases/download/v${_codexbar_ver}/CodexBarDesktop-v${_codexbar_ver}-linux-x86_64.tar.gz"
)
sha256sums=(
  '8b6fc1fc7959d912204b73bab69fdfafa0bf932eca9e1ea689e46472f581d0a4'
  '8806b570f5c68c279ef28cd74a77386a64f7ae3e35474e9a21eedef6d11e9e09'
)

check() {
  cd "$pkgname-$pkgver"
  make test-js
}

package() {
  cd "$pkgname-$pkgver"
  make install-system DESTDIR="$pkgdir" PREFIX=/usr

  local desktop_dir="$srcdir/CodexBarDesktop-v${_codexbar_ver}-linux-x86_64"
  local icons_dir="$pkgdir/usr/share/plasma/plasmoids/io.github.choiwheatley.codexbar/contents/icons"

  install -d "$icons_dir/providers"
  install -Dm644 "$desktop_dir"/Integrations/Omarchy/icons/ProviderIcon-*.svg "$icons_dir/providers/"
  if [ -f "$desktop_dir/THIRD_PARTY_NOTICES" ]; then
    install -Dm644 "$desktop_dir/THIRD_PARTY_NOTICES" "$icons_dir/THIRD_PARTY_NOTICES"
  fi
}
