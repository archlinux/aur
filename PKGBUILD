# Maintainer: Guillaume Horel <guillaume.horel@gmail.com>
# Contributor: Stefan Husmann <Stefan-Husmann@t-online.de>

pkgname=emacs-ess
pkgver=26.05.0
pkgrel=1
epoch=2
pkgdesc="Emacs Speaks Statistics: A Universal Interface for Statistical Analysis"
url="http://ess.r-project.org/"
arch=('any')
license=('GPL-3.0-only')
depends=('emacs' 'r')
makedepends=()
install=ess.install
source=("https://ess.r-project.org/ess-${pkgver}.tar.gz"
    "https://raw.githubusercontent.com/JuliaEditorSupport/julia-emacs/master/julia-mode-latexsubs.el")
sha256sums=('4737b60ea4ae83d7e7b02248bd0b829ba88f690b6ea0616fbe3e27d48ed17c70'
            '8df3be3fe0e262feba2193372d396c30e0632596521ff6bed2f06eb2c6fc9583')

prepare() {
  cd "ess-$pkgver"
  # Upstream moved ess-jags-d.el to lisp/obsolete/ but left an eager
  # (require 'ess-jags-d) in ess-site.el, which breaks byte-compilation.
  sed -i "/^(require 'ess-jags-d)$/d" lisp/ess-site.el
  cp "${srcdir}/julia-mode-latexsubs.el" lisp
}

package() {
  cd "ess-$pkgver"
  make DESTDIR="$pkgdir"/usr INFODIR="$pkgdir"/usr/share/info/ install
}
