# shellcheck shell=bash disable=SC2034,SC2154

# Maintainer: Damien Flament <damien dot flament at gmx dot com>

pkgname='compress-pdf'
pkgver=3.0.0
pkgrel=1
pkgdesc="A simple tool that allows you to compress PDF files"
url='https://github.com/itsfoss/compress-pdf'
license=('GPL-3.0-or-later')

arch=('x86_64')
makedepends=('meson' 'blueprint-compiler')
depends=('glib2' 'gtk4' 'python' 'python-gobject' 'libadwaita' 'hicolor-icon-theme' 'ghostscript')


conflicts=('compress-pdf-bin' 'compress-pdf-git')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/itsfoss/compress-pdf/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('76cde8c3002a09f84f8829ea42f08871d06f5cbac2d620bc2d107be9f44a59b2')

function build {
  cd "compress-pdf-${pkgver}" || return

  rm -Rf build
  meson setup build
}

function package {
  cd "compress-pdf-${pkgver}" || return

  DESTDIR="$pkgdir" meson install -C build
}
