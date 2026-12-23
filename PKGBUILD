pkgname=sidepanel-hyprland-stealth-git
_repo=live-meeting-assistant
pkgver=r442.15c586d
pkgrel=1
pkgdesc="Hyprland plugin that leaves sidepanel windows out of screen sharing"
arch=(x86_64)
url="https://github.com/paranoica/live-meeting-assistant"
license=(AGPL-3.0-or-later)
depends=(hyprland)
makedepends=(git gcc pkgconf pixman libdrm libinput systemd-libs wayland libxkbcommon)
provides=(sidepanel-hyprland-stealth)
conflicts=(sidepanel-hyprland-stealth)
install=sidepanel-hyprland-stealth.install
source=("$_repo::git+$url.git")
sha256sums=(SKIP)

pkgver() {
  cd "$_repo"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  make -C "$_repo/apps/hyprland-plugin"
}

package() {
  install -Dm755 "$_repo/apps/hyprland-plugin/sidepanel-stealth.so" -t "$pkgdir/usr/lib/sidepanel/"
  install -Dm644 "$_repo/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
