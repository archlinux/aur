# Maintainer: Christian Zugno < chriszugno [at] gmail [dot] com >
# Maintainer: dllud <dllud riseup net>
# Contributor: Kazuo Teramoto < kaz.rag [at] gmail [dot] com >

pkgname=stig-git
pkgver=v0.15.0a0.r13.g98c8ad7
pkgrel=1
pkgdesc='TUI and CLI client for the Transmission daemon'
url='https://github.com/rndusr/stig'
depends=(
  'python'
  'python-aiohttp'
  'python-async-timeout'
  'python-bidict'
  'python-blinker'
  'python-natsort'
  'python-pyxdg'
  'python-urwid'
  'python-urwidtrees'
  'python-wcwidth'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-setuptools'
)
optdepends=(
  'python-aiohttp-socks: proxy support'
  'python-pprofile: profiling'
  'python-setproctitle: prettifies the process name'
)
license=('GPL-3.0-or-later')
arch=('any')
provides=('stig')
conflicts=('stig')
source=("git+https://github.com/rndusr/stig.git")
sha256sums=('SKIP')

pkgver() {
	cd stig
	printf "%s" "$(git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g')"
}

prepare() {
  cd stig
  printf '%s\n' 'include stig/settings/default.theme' >> MANIFEST.in
}

build() {
  cd stig
  python -m build --wheel --no-isolation
}

package() {
  cd stig
  python -m installer --destdir="$pkgdir" dist/*.whl
}
