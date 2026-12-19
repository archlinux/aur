# Maintainer: Iris Nkrichronos <irisnk@elrant.team>
# Build from the repo root: PKGDEST=dist SRCDEST=dist makepkg -si

pkgname=clawd-pet
pkgver=0.3.1
pkgrel=1
pkgdesc="Clawd mascot as a terminal Tamagotchi pet, with clawdsay cowfiles"
url="https://github.com/code-irisnk/clawd-pet"
license=('MIT')
arch=('any')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('cowsay')
optdepends=('cowsay: clawdsay command')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('93ab7dc403ebf71bd405cd5c79a0850132582b0d90c859b606e924afe9a672da')

build() {
  cd "${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  # The cowsay test regenerates cows/ in place, so run the suite on a copy.
  local _CHECK_DIR="${srcdir}/check"
  rm -rf "${_CHECK_DIR}"
  cp -a "${pkgname}-${pkgver}" "${_CHECK_DIR}"
  cd "${_CHECK_DIR}"
  PYTHONPATH="${_CHECK_DIR}" python -m unittest discover -s tests
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -dm755 "${pkgdir}/usr/share/${pkgname}/cows"
  cp -a cows/*.cow "${pkgdir}/usr/share/${pkgname}/cows/"

  sed -e 's|^COWS_DIR=.*|COWS_DIR="/usr/share/clawd-pet/cows"|' \
      -e '/^SCRIPT_DIR=/d' -e '/^PROJECT_DIR=/d' bin/clawdsay \
    | install -Dm755 /dev/stdin "${pkgdir}/usr/bin/clawdsay"

  install -Dm644 "${pkgname}.1" "${pkgdir}/usr/share/man/man1/${pkgname}.1"
  ln -s "${pkgname}.1" "${pkgdir}/usr/share/man/man1/clawdsay.1"

  install -Dm644 README.md cows/ALIASES.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
