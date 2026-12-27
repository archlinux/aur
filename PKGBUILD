# Maintainer: agony <27015 at riseup dot net>

pkgname=usb-rea
pkgver=0.7.29
pkgrel=1
pkgdesc='Reverse engineer USB gadgets: capture, diff, infer and generate open drivers'
arch=('any')
url='https://github.com/emirmrkaljevic/usb-rea'
license=('MIT')
depends=('python' 'python-mcp' 'python-pydantic' 'python-pyusb')
optdepends=('hwdata: vendor and product names in lookup'
            'wireshark-cli: live capture with usbmon')
makedepends=('python-build' 'python-hatchling' 'python-installer')
checkdepends=('lua' 'python-numpy' 'python-pillow' 'python-pytest' 'wireshark-cli')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname}/${pkgname//-/_}-${pkgver}.tar.gz")
sha256sums=('197d4e35e8785b42588b3e645f8f3d3d803de54d2f5f1a097fa7a7232001e486')

build() {
  cd "${pkgname//-/_}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname//-/_}-${pkgver}"
  # test_public_pcaps.py downloads captures from wiki.wireshark.org
  PYTHONPATH="${PWD}/src" python -m pytest -q --ignore=tests/test_public_pcaps.py
}

package() {
  cd "${pkgname//-/_}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/*.md -t "${pkgdir}/usr/share/doc/${pkgname}/docs"
}
