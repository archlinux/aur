# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgbase=hem-plugins-git
_pkgbase=hem-plugins
pkgname=(
	hem-assistant-git
	hem-look-git
	hem-msiecctl-git
	hem-powerprofile-git
	hem-shade-git
	hem-updates-git
)
pkgver=r1.9cc6f71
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
	provides=("hem-$1")
	conflicts=("hem-$1")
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
	_install assistant
}

# https://github.com/dimgerasimou/loom isn't in the repositories or the AUR
package_hem-look-git() {
	pkgdesc="Wallpapers and themes of loom for the hem desktop shell"
	depends=(hem)
	optdepends=('loom: what it shows and changes')
	_install look
}

# https://github.com/dimgerasimou/msiecctl isn't either
package_hem-msiecctl-git() {
	pkgdesc="Charge limit of MSI laptops for the hem desktop shell"
	depends=(hem)
	optdepends=('msiecctl: what sets it')
	_install msiecctl
}

# nor https://github.com/dimgerasimou/powerprofile
package_hem-powerprofile-git() {
	pkgdesc="Power profiles of powerprofile for the hem desktop shell"
	depends=(hem)
	optdepends=('powerprofile: what sets them')
	_install powerprofile
}

# nor https://github.com/dimgerasimou/shade
package_hem-shade-git() {
	pkgdesc="Brightness of monitors and the keyboard through shade, for the hem desktop shell"
	depends=(hem)
	optdepends=('shade: what changes it')
	_install shade
}

package_hem-updates-git() {
	pkgdesc="Updates of Arch Linux for the hem desktop shell"
	depends=(hem fakeroot pacman-contrib)
	optdepends=(
		'kitty: default terminal for installing them'
		'paru: updates from the AUR, and installing them'
	)
	_install updates
}
