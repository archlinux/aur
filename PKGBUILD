# shellcheck shell=bash disable=SC2034,SC2154

# Maintainer: Damien Flament <damien dot flament at gmx dot com>

pkgname='compress-pdf-bin'
pkgver=3.0.0
pkgrel=2
pkgdesc="A simple tool that allows you to compress PDF files (prebuilt release)"
url='https://github.com/itsfoss/compress-pdf'
license=('GPL-3.0-only')

arch=('any')
depends=('glib2' 'gtk4' 'dconf' 'python' 'python-gobject' 'bash' 'libadwaita' 'hicolor-icon-theme' 'ghostscript')

conflicts=('compress-pdf' 'compress-pdf-git')

source=("https://github.com/itsfoss/compress-pdf/releases/download/v${pkgver}/compress-pdf_${pkgver}_all.deb")
sha256sums=('2e1cb7f61dc55cbbf129cf28959e39da1bd486e11e9a558717124fb92ae7c550')

function package {
  tar -xf data.tar.xz -C "${pkgdir}"
}
