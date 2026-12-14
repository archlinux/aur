pkgname=cache-cleanup-hook
pkgver=1.0.0
pkgrel=1
pkgdesc="Clean up empty download directories in Pacman cache"
arch=('any')
url="https://bbs.archlinux.org/viewtopic.php?pid=2315219#p2315219"
license=('unknown')
source=("99-cache-cleanup.hook")
sha256sums=('bfa585aa9fa81f3c101c192a89073077e3125084eb78db4ef7672d3018d8b4e6')

package() {
	install -vDm644 "${srcdir}/99-cache-cleanup.hook" -t "${pkgdir}/etc/pacman.d/hooks/"
}
