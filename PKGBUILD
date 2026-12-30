# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgbase=hem-plugins-git
_pkgbase=hem-plugins
pkgname=(
	hem-assistant-git
	hem-look-git
	hem-memory-git
	hem-msiecctl-git
	hem-ollama-git
	hem-powerprofile-git
	hem-shade-git
	hem-updates-git
)
pkgver=r3.33a0228
pkgrel=1
pkgdesc="Plugins for the hem desktop shell"
arch=(any)
url="https://github.com/dimgerasimou/hem-plugins"
license=(GPL-3.0-or-later)
makedepends=(git)
source=("$_pkgbase::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgbase"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_install() {
	make -C "$_pkgbase" DESTDIR="$pkgdir" PLUGINS="$1" install
}

package_hem-assistant-git() {
	pkgdesc="Assistant for the hem desktop shell, with a model that runs on this computer"
	depends=(hem curl ollama)
	optdepends=(
		'hex-bin: speak instead of typing'
		'w3m: let it read pages on the web'
		'wl-clipboard: copy answers'
		'xdg-utils: open links'
	)
	provides=(hem-assistant)
	conflicts=(hem-assistant)
	_install assistant
}

package_hem-look-git() {
	pkgdesc="Wallpapers and themes of loom for the hem desktop shell"
	depends=(hem loom-theme)
	provides=(hem-look)
	conflicts=(hem-look)
	_install look
}

package_hem-memory-git() {
	pkgdesc="Memory and graphics memory in use, for the hem desktop shell"
	depends=(hem)
	optdepends=('nvidia-utils: memory of NVIDIA cards')
	provides=(hem-memory)
	conflicts=(hem-memory)
	_install memory
}

package_hem-msiecctl-git() {
	pkgdesc="Charge limit of MSI laptops for the hem desktop shell"
	depends=(hem msiecctl)
	provides=(hem-msiecctl)
	conflicts=(hem-msiecctl)
	_install msiecctl
}

package_hem-ollama-git() {
	pkgdesc="Loaded models of Ollama for the hem desktop shell"
	depends=(hem curl ollama)
	provides=(hem-ollama)
	conflicts=(hem-ollama)
	_install ollama
}

package_hem-powerprofile-git() {
	pkgdesc="Power profiles of powerprofile for the hem desktop shell"
	depends=(hem powerprofile)
	provides=(hem-powerprofile)
	conflicts=(hem-powerprofile)
	_install powerprofile
}

package_hem-shade-git() {
	pkgdesc="Brightness of monitors and the keyboard through shade, for the hem desktop shell"
	depends=(hem shade)
	provides=(hem-shade)
	conflicts=(hem-shade)
	_install shade
}

package_hem-updates-git() {
	pkgdesc="Updates of Arch Linux for the hem desktop shell"
	depends=(hem fakeroot pacman-contrib)
	optdepends=(
		'kitty: default terminal for installing them'
		'paru: updates from the AUR, and installing them'
	)
	provides=(hem-updates)
	conflicts=(hem-updates)
	_install updates
}
