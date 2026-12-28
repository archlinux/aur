# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com
# Contributor: Robin Candau <antiz@archlinux.org>
# Contributor: jyantis <yantis@yantis.net>
# Contributor: AndyRTR <andyrtr@archlinux.org>
# Contributor: Jan de Groot <jgc@archlinux.org>

set -u
pkgbase=poppler
pkgname=('poppler' 'poppler-glib' 'poppler-qt5' 'poppler-qt6')
pkgver=26.12.0.r33.g92243a8de
pkgrel=1
arch=(x86_64)
arch+=('i686' 'aarch64')
license=('GPL-2.0-only'
         'GPL-3.0-or-later'
         'LGPL-2.0-or-later'
         'LGPL-2.1-or-later'
         'MIT'
         'HPND-sell-variant')
makedepends=('libjpeg-turbo' 'libgcc' 'libstdc++' 'cairo' 'fontconfig' 'openjpeg2'
             'gtk3' 'pkgconfig' 'lcms2' 'gobject-introspection' 'icu'
             'qt5-base' 'qt6-base' 'git' 'nss' 'gpgmepp' 'gtk-doc' 'curl' 'poppler-data'
             'cmake' 'python' 'boost' 'glib2-devel')
checkdepends=('noto-fonts-cjk')
options=('!emptydirs')
url="https://poppler.freedesktop.org/"
source=("git+https://gitlab.freedesktop.org/poppler/poppler.git#tag=${pkgbase}-${pkgver}?signed"
        test::git+https://gitlab.freedesktop.org/poppler/test.git#commit=0ef006dca68d2206387eca1d36ae06733812e387
)
md5sums=('ec3e5da61f712fb92ff586732b3e981c'
         'd3dc1461ead95f6fd3ed27a9db4a2097')
sha256sums=('7dd0c48d36e8b4b0c241fc6c5340995261225a63d4e6135634186d40051ebcde'
            '471237858abcae53edf5f2bbf56a4a518b70ae77c9da1276917872386c3d13c6')
validpgpkeys=('CA262C6C83DE4D2FB28A332A3A6A4DB839EAA6D7') # Albert Astals Cid <aacid@kde.org>

_srcdir="${pkgbase}"
pkgbase+='-git'
_pkgver="${pkgver%%.r*}"
options+=('!debug')
if [[ "${pkgbase}" = *'-git' ]]; then
  pkgname=("${pkgname[@]/%/-git}")
  source[0]="${source[0]%%\#*}"
  md5sums[0]='SKIP'
  sha256sums[0]='SKIP'
  source[1]="${source[1]%%\#*}"
  md5sums[1]='SKIP'
  sha256sums[1]='SKIP'
  #unset source[1];     source=("${source[@]}")
  #unset md5sums[1];    md5sums=("${md5sums[@]}")
  #unset sha256sums[1]; sha256sums=("${sha256sums[@]}")
pkgver() {
  local -
  set -u
  cd "${_srcdir}"
  git describe --long | sed -e 's/\([^-]*-g\)/r\1/' -e 's/-/./g' -e 's:^poppler\.::g'
}
elif [ "${_pkgver}" != "${pkgver}" ]; then
  source=("${source[@]/${pkgver}/${_pkgver}}")
pkgver() {
  local -
  set -u
  printf '%s\n' "${_pkgver}"
}
fi

build() {
  local -
  set -u
  local pkgbase="${pkgbase%-git}"
if [ ! -d 'build' ]; then
  cmake -B build -S "${pkgbase}" \
    -DCMAKE_INSTALL_PREFIX:PATH=/usr \
    -DCMAKE_INSTALL_LIBDIR=/usr/lib \
    -DENABLE_UNSTABLE_API_ABI_HEADERS=ON \
    -DENABLE_GTK_DOC=ON
fi
  set +u
  cmake --build build
}

check() {
  LANG=en_US.UTF8 ctest --test-dir build --output-on-failure
}

package_poppler() {
  pkgdesc="PDF rendering library based on xpdf 3.0"
  depends=('libjpeg-turbo' 'libgcc' 'libstdc++' 'cairo' 'fontconfig'
           'openjpeg2' 'lcms2' 'nss' 'curl' 'gpgmepp'
           'nspr' 'libpng' 'freetype2' 'zlib' 'libtiff' 'glibc'
           'harfbuzz')
  optdepends=('poppler-data: highly recommended encoding data to display PDF documents with certain encodings and characters')
  provides=('libpoppler.so' 'libpoppler-cpp.so')
  conflicts=("poppler-qt3<${pkgver}" "poppler-qt4<${pkgver}")
  ___depends+=('brotli')
  ___provides+=("poppler=${pkgver}")
  ___conflicts+=('poppler')

  DESTDIR="${pkgdir}" cmake --install build

  # cleanup for splitted build
  rm -vrf "${pkgdir}"/usr/include/poppler/{glib,qt5,qt6}
  rm -vf "${pkgdir}"//usr/lib/libpoppler-{glib,qt5,qt6}.*
  rm -vf "${pkgdir}"/usr/lib/pkgconfig/poppler-{glib,qt5,qt6}.pc
  rm -vrf "${pkgdir}"/usr/{lib,share}/gir*
  rm -vrf "${pkgdir}"/usr/share/gtk-doc

  # license
  mkdir -p "${pkgdir}"/usr/share/licenses/${pkgname}
  install -m644 "${srcdir}"/${pkgbase}/{COPYING,COPYING3,README-XPDF,README.contributors} "${pkgdir}"/usr/share/licenses/${pkgname}/
}

package_poppler-glib() {
  pkgdesc="Poppler glib bindings"
  depends=("poppler=${pkgver}" 'glib2' 'libgcc' 'libstdc++' 'freetype2' 'cairo' 'glibc')
  provides=('libpoppler-glib.so')
  ___conflicts=('poppler-glib')
  ___provides+=("poppler-glib=${pkgver}")

  cd build

  make -C glib DESTDIR="${pkgdir}" install
  install -m755 -d "${pkgdir}/usr/lib/pkgconfig"
  install -m644 poppler-glib.pc "${pkgdir}/usr/lib/pkgconfig/"
  rm -vf "${pkgdir}"/usr/lib/libpoppler.*
  rm -vf "${pkgdir}/usr/bin/poppler-glib-demo"

  # license
  mkdir -p "${pkgdir}"/usr/share/licenses/${pkgname}
  install -m644 "${srcdir}"/${pkgbase}/{COPYING,COPYING3,README-XPDF,README.contributors} "${pkgdir}"/usr/share/licenses/${pkgname}/
}

package_poppler-qt5() {
  pkgdesc="Poppler Qt5 bindings"
  depends=("poppler=${pkgver}" 'qt5-base' 'lcms2' 'freetype2' 'libgcc' 'libstdc++' 'glibc')
  provides=('libpoppler-qt5.so')
  ___conflicts=('poppler-qt5')
  ___provides+=("poppler-qt5=${pkgver}")

  cd build
  make -C qt5 DESTDIR="${pkgdir}" install
  install -m755 -d "${pkgdir}/usr/lib/pkgconfig"
  install -m644 poppler-qt5.pc "${pkgdir}/usr/lib/pkgconfig/"

  # license
  mkdir -p "${pkgdir}"/usr/share/licenses/${pkgname}
  install -m644 "${srcdir}"/${pkgbase}/{COPYING,COPYING3,README-XPDF,README.contributors} "${pkgdir}"/usr/share/licenses/${pkgname}/
}

package_poppler-qt6() {
  pkgdesc="Poppler Qt6 bindings"
  depends=("poppler=${pkgver}" 'qt6-base' 'lcms2' 'freetype2' 'libgcc' 'libstdc++' 'glibc')
  provides=('libpoppler-qt6.so')
  ___conflicts=('poppler-qt6')
  ___provides+=("poppler-qt6=${pkgver}")

  cd build
  make -C qt6 DESTDIR="${pkgdir}" install
  install -m755 -d "${pkgdir}/usr/lib/pkgconfig"
  install -m644 poppler-qt6.pc "${pkgdir}/usr/lib/pkgconfig/"

  # license
  mkdir -p "${pkgdir}"/usr/share/licenses/${pkgname}
  install -m644 "${srcdir}"/${pkgbase}/{COPYING,COPYING3,README-XPDF,README.contributors} "${pkgdir}"/usr/share/licenses/${pkgname}/
}

_fn_pkggit() {
  local -
  set -u
  if [ "${pkgbase%-git}" != "${pkgbase}" ]; then
    local _p _f _s _r
    for _p in "${pkgname[@]%-git}"; do
      #eval "package_${_p}-git() { package_${_p} \"\$@\"; }" # not makepkg --printsrcinfo compatible
      _f="$(declare -f "package_${_p}")"
      _s=$'\n{'                  _r=$'\n{ local -; set -u; '; _f="${_f/${_s}/${_r}}"
      _s="package_${_p}";        _r="${_s}-git";      _f="${_f/${_s}/${_r}}"
      _s=' ___';                 _r=' ';              _f="${_f//${_s}/${_r}}"
      _s='${pkgbase}';           _r='${_srcdir}';     _f="${_f//${_s}/${_r}}"
      #_s='${pkgname}-${pkgver}'; _r='${_srcdir}';     _f="${_f//${_s}/${_r}}"
      _s='${pkgver}';            _r='${_pkgver}';    _f="${_f//${_s}/${_r}}"
      eval "${_f}" #; declare -f "package_${_p}-git" 1>&2
    done
    _f="$(declare -f "build")"
    _s='$pkgname-$pkgver';         _r='${_srcdir}';     _f="${_f/${_s}/${_r}}"
    eval "${_f}" #; declare -f 'build' 1>&2
  fi
}
_fn_pkggit
set +u
