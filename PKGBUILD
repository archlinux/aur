# shellcheck shell=bash disable=SC2034,SC2154

# Maintainer: Damien Flament <damien dot flament at gmx dot com>

pkgname='tine-outliner-bin'
pkgver=0.9.3
pkgrel=1
pkgdesc="A fast, local, Logseq-compatible outliner (prebuilt release)"
url='https://tine.page/'
license=('AGPL-3.0-only')

arch=('x86_64' 'aarch64')
depends=('webkit2gtk-4.1' 'glib2' 'gdk-pixbuf2' 'libsoup3' 'gtk3' 'cairo' 'dbus' 'libgcc' 'libx11' 'hicolor-icon-theme')

conflicts=('tine-outliner' 'tine-outliner-git')

_source_base="https://github.com/martinkoutecky/tine/releases/download/v${pkgver}/Tine_${pkgver}"
source_x86_64=("${_source_base}_amd64.deb")
source_aarch64=("${_source_base}_arm64.deb")
sha256sums_x86_64=('20dc5665475db9a4014327b1595256d1ec55fb7643804b111b599be76fac6cf3')
sha256sums_aarch64=('e1632c13acddb0c252be4a9f48d3da0a39705fd5e649da77cec31f9275e989b0')

function package {
  tar -xf data.tar.gz -C "${pkgdir}"
}
