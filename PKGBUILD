# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=hem-git
_pkgname=hem
pkgver=r31.e35ed33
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
# Not in the repositories: shade for the brightness, powerprofile for power profiles,
# and loom for the look panel (https://github.com/dimgerasimou)
optdepends=(
	'bluez: Bluetooth'
	'bluez-utils: turn on Bluetooth that is blocked'
	'cliphist: clipboard in the launcher'
	'hyprland>=0.55: tags, layouts, the overview and the rest hem asks of the compositor'
	'hyprsunset: night light'
	'kitty: default terminal, for updates, nmtui and terminal programs'
	'libnotify: show mistakes in the settings'
	'libqalculate: calculator in the launcher'
	'networkmanager: network and Wi-Fi'
	'noto-fonts-emoji: emoji in the launcher'
	'ollama: the assistant, with a model such as qwen3.5:4b'
	'pacman-contrib: updates from the repositories'
	'fakeroot: needed by checkupdates from pacman-contrib'
	'paru: updates from the AUR, and installing them'
	'power-profiles-daemon: power profiles'
	'qsgreet: lock screen and login screen'
	'qt6-imageformats: WebP and TIFF pictures'
	'tesseract: copy text from the screen, with the tesseract-data of your languages'
	'ttf-nerd-fonts-symbols: Nerd Font icons'
	'upower: battery and charger'
	'w3m: let the assistant read pages on the web'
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
