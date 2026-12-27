# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# MOSS language (compiler + runtime + adaptation system + 51 stdlib modules +
# native C99 self-hosted compiler) for Arch Linux / CachyOS.
# Companion package to the `moss` application package: installs `moss-lang`
# (never bare `/usr/bin/moss`).

pkgname=moss-language
pkgver=0.7.0
pkgrel=1
pkgdesc="The MOSS language: native-first compiler, runtime, symbolic law verifier, and stdlib (zero third-party deps)."
arch=('x86_64')
url="https://gitlab.com/Bingusfan360/mahoraga-language"
license=('AGPL-3.0-or-later')
depends=('python>=3.12' 'gcc')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
options=('!debug')
source=("$url/-/archive/v${pkgver}/mahoraga-language-v${pkgver}.tar.gz")
sha256sums=('42244f5ab137932d31a766a20d5b7035eed6980d0f543e2183065d85bfd3766e')

build() {
  cd "mahoraga-language-v${pkgver}"
  python -m build --wheel --no-isolation
  MOSS_USE_PYTHON=1 bash bootstrap/build.sh >/dev/null
}

package() {
  cd "mahoraga-language-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 bootstrap/out/moss-bootstrap "$pkgdir/usr/lib/moss-language/moss-bootstrap"
  install -d "$pkgdir/usr/share/moss-language/std"
  cp -a std/*.moss "$pkgdir/usr/share/moss-language/std/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
