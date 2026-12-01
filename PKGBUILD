# Maintainer: Sasha Chernyakov <sascherny@gmail.com>
pkgname=mtk-log-util-git
pkgver=r30.34d04ca
pkgrel=1
pkgdesc="Mtkclient wrapper for logs from a mediatek device"
arch=('any')
url="https://github.com/chkndrp/mtk-log-util"
license=('GPL-3.0-or-later')
depends=('python' 'mtkclient')
makedepends=('git')
provides=('mtk-log-util')
conflicts=('mtk-log-util')
source=("$pkgname::git+$url.git#branch=master")
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$pkgname"

	# Use system mtkclient instead of the bundled git submodule
	sed -i "s|MTK_CLIENT_CMD = 'python mtkclient/mtk.py'|MTK_CLIENT_CMD = 'mtk'|" logutil.py
}

package() {
	cd "$pkgname"

	install -Dm755 logutil.py "$pkgdir"/usr/bin/mtk-log-util
	install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
	install -Dm644 README.md "$pkgdir"/usr/share/doc/$pkgname/README.md
}
