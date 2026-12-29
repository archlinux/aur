# Maintainer: yegorius <yegorius at domic dot us>

pkgname=dash-static-musl-libedit
_pkgbase=dash
pkgver=0.5.13.5
_libedit_ver=20260512-3.1
_ncurses_ver=6.6
pkgrel=3
pkgdesc="A POSIX compliant shell that aims to be as small as possible. Static build with libedit and musl."
arch=('x86_64' 'aarch64')
url="http://gondor.apana.org.au/~herbert/dash/"
license=('BSD-3-Clause' 'MIT')
provides=("$_pkgbase")
conflicts=("$_pkgbase")
makedepends=('musl' 'gcc' 'make')
optdepends=('dashbinsh')
options=('!lto')
install=dash.install
source=(
  "http://gondor.apana.org.au/~herbert/dash/files/${_pkgbase}-${pkgver}.tar.gz"
  "https://thrysoee.dk/editline/libedit-${_libedit_ver}.tar.gz"
  "https://ftp.gnu.org/pub/gnu/ncurses/ncurses-${_ncurses_ver}.tar.gz"
)
sha512sums=('ae326c110713a9da6b7afb977ca6fd931793b03011f0a7aa2c42e873f116ed09448deea9ef5ca4515fe3afe24e210e0aaa580f7de89934edda9cf31ee44c94dd'
            '8d6d04f4d50e7f30bf426b009454400d3ad9a840ddf075cc5eabd9a551f325f923c02d56d7b4535820a613ff01c5f77074b6df9e8e83a1f6bb4124dd87133623'
            '02647baae53abc844fbadee5b0a2187ad073125c4e8950df6d1c4feb781cb74ba64fb838cedfee2c246c39932187f6775b1df124f18b99a4233f0d98c72191de')
b2sums=('cef313ea867c45393b4739b71ff5320ca365cb15b3a7772c7c1a9cf2a2663a2c7b86cfe49d12076144152364e6411a7c5a8bbfd74f20400416c9cee9351eb049'
        '5368e7e004424bd03c5900bb535705dd8b3a03e4ad056ed28ab58e62e4bf70f81a696dc041d299563ee8dae91b0361f7fd5d0942be692d78fea33dfc18c08eef'
        '8863ce3091fc72f23d12fe5913ea07c783e907cd8454b1c2b782f3e6bb91110cbfc4c52b8f0404eabd0d2041211183614e9d7f125ef8deeb23237b031f61fca0')

build() {
  export CC="musl-gcc -fno-link-libatomic"
  local _deps="${srcdir}/_deps"

  # Build minimal static ncurses/tinfo for libedit
  # --disable-widec: libedit implements widechar support itself, and doesn't need it from ncurses
  # --enable-overwrite: put headers directly into ${_deps}/include/ instead of ${_deps}/include/ncurses/
  cd "${srcdir}/ncurses-${_ncurses_ver}"
  ./configure \
    --prefix="${_deps}" \
    --without-shared \
    --with-normal \
    --without-debug \
    --without-profile \
    --without-cxx \
    --without-cxx-binding \
    --without-ada \
    --without-progs \
    --without-manpages \
    --without-tests \
    --disable-db-install \
    --disable-widec \
    --enable-overwrite \
    --with-termlib \
    --with-default-terminfo-dir=/usr/share/terminfo \
    --with-terminfo-dirs=/etc/terminfo:/lib/terminfo:/usr/share/terminfo
  make -C include
  make -C ncurses
  make -C include install
  make -C ncurses install

  # Build static libedit against staged tinfo
  cd "${srcdir}/libedit-${_libedit_ver}"
  CPPFLAGS="${CPPFLAGS} -I${_deps}/include -include stdc-predef.h" \
  LDFLAGS="${LDFLAGS} -L${_deps}/lib" \
  ./configure \
    --prefix="${_deps}" \
    --enable-static \
    --disable-shared \
    --disable-examples
  make V=1
  make install

  # Build static dash against staged libedit + tinfo
  # Note: dash's --enable-static overwrites LDFLAGS="-static", so pass -L via LIBS.
  cd "${srcdir}/${_pkgbase}-${pkgver}"
  CPPFLAGS="${CPPFLAGS} -I${_deps}/include" \
  LIBS="-L${_deps}/lib -ltinfo" \
  ./configure \
    --enable-static \
    --prefix=/usr \
    --with-libedit
  make V=1 LIBS="-L${_deps}/lib -ledit -ltinfo"
}

package() {
  cd "${srcdir}/${_pkgbase}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  strip "${pkgdir}/usr/bin/dash"
  install -m644 -D COPYING "${pkgdir}/usr/share/licenses/${_pkgbase}/COPYING"
  install -m644 -D "${srcdir}/libedit-${_libedit_ver}/COPYING" \
    "${pkgdir}/usr/share/licenses/${_pkgbase}/COPYING.libedit"
  install -m644 -D "${srcdir}/ncurses-${_ncurses_ver}/COPYING" \
    "${pkgdir}/usr/share/licenses/${_pkgbase}/COPYING.ncurses"
}
