# Maintainer: Nico <d3sox at protonmail dot com>
# Contributor: Alex Gagne [SpectralMemories] <aaalex12gagne@gmail.com>

pkgname=lazpaint-bin
_pkgname=lazpaint
pkgver=7.4
pkgrel=1
pkgdesc='Image editor, like PaintBrush or Paint.Net, written in Lazarus (Free Pascal). Binary release (Qt5)'
arch=('x86_64')
url='https://lazpaint.github.io/'
license=('GPL-3.0-or-later')
provides=("$_pkgname")
conflicts=("$_pkgname")
depends=('qt5pas' 'libx11')
optdepends=('python: run scripts'
            'tk: options dialogs in scripts')
source_x86_64=("https://github.com/bgrabitmap/${_pkgname}/releases/download/v${pkgver}/lazpaint${pkgver}_linux64_qt5.deb")
sha256sums_x86_64=('a742ecf7fc946d60d21115baa24d44ebd4adedf8f96a2bd2dd1cc711b1880532')

package() {
    cd "${pkgdir}"
    bsdtar xf "${srcdir}"/data.tar.zst
}
