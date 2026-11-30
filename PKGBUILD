# Maintainer: Nico <d3sox at protonmail dot com>
# Contributor: Alex Gagne [SpectralMemories] <aaalex12gagne@gmail.com>

pkgname=lazpaint-bin
_pkgname=lazpaint
pkgver=7.3
pkgrel=2
pkgdesc='Image editor, like PaintBrush or Paint.Net, written in Lazarus (Free Pascal). Binary release (Qt5)'
arch=('x86_64' 'i686')
url='https://lazpaint.github.io/'
license=('GPL3')
provides=("$_pkgname")
conflicts=("$_pkgname")
depends=('qt5pas' 'libx11')
optdepends=('python: run scripts')
source_x86_64=("https://github.com/bgrabitmap/${_pkgname}/releases/download/v${pkgver}/lazpaint${pkgver}_linux64_qt5.deb")
source_i686=("https://github.com/bgrabitmap/${_pkgname}/releases/download/v${pkgver}/lazpaint${pkgver}_linux32_qt5.deb")
sha256sums_x86_64=('603dbc27e2379e40cc69456cc105e09272c461e8a7419f88ab54593e0af48027')
sha256sums_i686=('f3282c2c16048e5c1a010b720e68c37b15756468a853b13c66d21393fd0c57ef')

package() {
    cd "${pkgdir}"
    # the x86_64 deb ships data.tar.zst, the i686 one data.tar.xz
    bsdtar xf "${srcdir}"/data.tar.*
}
