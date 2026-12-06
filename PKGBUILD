# Maintainer: ChoiWheatley <chltmdgus604 at naver dot com>
pkgname=codexbar-kde-git
pkgver=0.1.0.r0.g09592ed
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
makedepends=('git')
checkdepends=('nodejs' 'python')
optdepends=(
  'codexbar-cli: official CodexBar CLI from AUR'
  'curl: required by codexbar-kde-install-upstream'
  'python: required by codexbar-kde-install-upstream'
)
provides=('codexbar-kde')
conflicts=('codexbar-kde')
install=codexbar-kde.install
source=(
  "$pkgname::git+$url.git"
  "https://github.com/steipete/CodexBar/releases/download/v${_codexbar_ver}/CodexBarDesktop-v${_codexbar_ver}-linux-x86_64.tar.gz"
)
sha256sums=(
  'SKIP'
  '8806b570f5c68c279ef28cd74a77386a64f7ae3e35474e9a21eedef6d11e9e09'
)

pkgver() {
  cd "$pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

check() {
  cd "$pkgname"
  make test-js
}

package() {
  cd "$pkgname"
  make install-system DESTDIR="$pkgdir" PREFIX=/usr
  mv "$pkgdir/usr/share/licenses/codexbar-kde" "$pkgdir/usr/share/licenses/$pkgname"

  local desktop_dir="$srcdir/CodexBarDesktop-v${_codexbar_ver}-linux-x86_64"
  local icons_dir="$pkgdir/usr/share/plasma/plasmoids/io.github.choiwheatley.codexbar/contents/icons"

  install -d "$icons_dir/providers"
  install -Dm644 "$desktop_dir"/Integrations/Omarchy/icons/ProviderIcon-*.svg "$icons_dir/providers/"
  if [ -f "$desktop_dir/THIRD_PARTY_NOTICES" ]; then
    install -Dm644 "$desktop_dir/THIRD_PARTY_NOTICES" "$icons_dir/THIRD_PARTY_NOTICES"
  fi
}
