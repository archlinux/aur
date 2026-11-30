# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>
# Contributor: Jeremy Gust <jeremy AT plasticsoup DOT net>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Batuhan Baserdem <lastname dot firstname at gmail>

pkgname=python-desktop-notifier
pkgdesc='Python library for cross-platform desktop notifications'
pkgver=6.3.0
pkgrel=1
url='https://github.com/SamSchott/desktop-notifier'
arch=(any)
license=('MIT')
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-sphinx'
  'python-sphinx-autoapi'
  'python-sphinx-furo'
  'python-sphinx_mdinclude'
  'python-wheel'
)
depends=(
  'python'
  'python-bidict'
  'python-certifi'
  'python-charset-normalizer'
  'python-dbus-fast'
  'python-immutabledict'
  'python-packaging'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
b2sums=('26a2934547d94d6fd757160229831a6693b0217b9f8fe90d0ba040b44c4d791d81ed218e21eaac409c81af206aa0096aab46904ae7982bc58acd96d9b8e47e01')

build() {
  cd "desktop-notifier-${pkgver}"

  python -m build --wheel --no-isolation
  sphinx-build -b html docs docs/_build/html
}

package() {
  cd "desktop-notifier-${pkgver}"

  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -vD -t "${pkgdir}/usr/share/licenses/${pkgname}/" -m644 LICENSE

  cd docs/_build/html
  find . -type f -not -path '*/.*' \
    -exec install -vD -m644 {} -T "${pkgdir}/usr/share/doc/${pkgname}/{}" \;
}
