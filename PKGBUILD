# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=hem-git
_pkgname=hem
pkgver=r33.65cb6bb
pkgrel=1
pkgdesc="Desktop shell for Hyprland: bar, panels, notifications, launcher, popup, power menu and password prompt"
arch=(x86_64)
url="https://github.com/dimgerasimou/hem"
license=(GPL-3.0-or-later BSD-3-Clause Apache-2.0 MIT)
depends=(
	'quickshell>=0.3'
	pipewire-audio
	polkit
	qt6-declarative
	wireplumber
)
makedepends=(git)
optdepends=(
	'bluez: Bluetooth'
	'bluez-utils: turn on Bluetooth that is blocked'
	'cliphist: clipboard in the launcher'
	'hyprland>=0.55: tags, layouts, the overview and the rest hem asks of the compositor'
	'hyprsunset: night light'
	'kitty: default terminal, for nmtui and terminal programs'
	'libnotify: show mistakes in the settings'
	'libqalculate: calculator in the launcher'
	'networkmanager: network and Wi-Fi'
	'noto-fonts-emoji: emoji in the launcher'
	'power-profiles-daemon: power profiles'
	'qsgreet: lock screen and login screen'
	'qt6-imageformats: WebP and TIFF pictures'
	'tesseract: copy text from the screen, with the tesseract-data of your languages'
	'ttf-nerd-fonts-symbols: Nerd Font icons'
	'upower: battery and charger'
	'wl-clipboard: copy screenshots, and from the launcher and notifications'
	'xdg-utils: open links in notifications'
)
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$_pkgname"
	make
}

package() {
	cd "$_pkgname"
	make DESTDIR="$pkgdir" install
	install -Dm644 -t "$pkgdir/usr/share/doc/hem" README.md docs/desk.lua
}
