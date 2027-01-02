# Maintainer: Pedro Ribeiro Mendes Júnior <pedrormjunior@gmail.com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Jack Random, <jack(at)random(dot)to>
# previous: csllbr; Popsch <popsch@gmx.net>
# Thanks to the maintainers and contributors of the mu binary package

_reponame=mu
pkgname=mu-git
pkgver=1.14.5.pre3.r8004
pkgrel=2
epoch=2
pkgdesc="mu and mu4e from git"
arch=(x86_64)
url="https://www.djcbsoftware.nl/code/mu/"
depends=(xapian-core libxapian.so gmime3 glib2 fmt libfmt.so guile
         readline libreadline.so poppler-glib libseccomp)
# cmake is required for meson to find tl-expected
makedepends=(git meson cmake cli11 tl-expected emacs)
optdepends=('emacs: mu4e support')
license=(GPL-3.0-or-later)
provides=(mu)
conflicts=(mu)
source=('git+https://github.com/djcb/mu.git')
md5sums=('SKIP')

pkgver() {
    cd "${srcdir}/${_reponame}" || return 1
    _lastversion=$(awk '/  version:/ {print $2}' meson.build |
                       head -n1|tr -d \' | tr -d \, | tr - .)
    printf %s.r%s "${_lastversion}" "$(git rev-list --count HEAD)"
}

build() {
    cd "${srcdir}/${_reponame}" || return 1
    meson setup --prefix=/usr --libexecdir=lib/mu --buildtype=plain \
          --wrap-mode=nodownload \
          -Dscm=enabled -Dpoppler=enabled -Dreadline=enabled \
          -Dcld2=disabled build
    ninja -C build
}

check() {
    cd "${srcdir}/${_reponame}" || return 1
    meson test -C build
}

package() {
    cd "${srcdir}/${_reponame}" || return 1
    DESTDIR="${pkgdir}" ninja -C build install
}
