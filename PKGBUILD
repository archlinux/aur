# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=templates_parser
pkgdesc='Ada tools to create templated text streams, such as dynamic HTML documents.'
pkgver=27.0w
pkgrel=3

url='https://github.com/AdaCore/templates-parser'
arch=(x86_64)
license=(GPL-3.0-or-later 'GPL-3.0-or-later WITH GCC-exception-3.1')   # The tools have no runtime exception.


options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada xmlada)

makedepends=(
  gprbuild
  python-sphinx
  python-sphinx_rtd_theme
  texlive-binextra
  texlive-fontsrecommended
  texlive-latexextra
)


_srcdir="templates_parser-${pkgver}-20260324-1652A-src"


source=("https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/templates_parser-src.tar.gz")
sha256sums=('753e355a1cbd71996b161eb10253ad42a64f5a1588d2abc118bd3a541eabf359')


build() {
  cd "${_srcdir}"

  # Always build the XML support. Upstream's auto-detection of XML/Ada
  # depends on the build environment, so the result would otherwise vary.
  #
  make PROCESSORS=0 \
       DEFAULT_LIBRARY_TYPE=relocatable \
       prefix=/usr \
       TP_XMLADA=Installed \
       setup

  # Pass makepkg's flags. The project puts ADAFLAGS after the release mode's -O2, and already uses LDFLAGS.
  #
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"

  ADAFLAGS="$_ada_flags" make PROCESSORS=0

  # The docs' output goes to log files, so show their ends if the build fails.
  #
  make build-doc \
    1>build-docs-warnings.log \
    2>build-docs-errors.log \
    || { tail -n 40 build-docs-warnings.log build-docs-errors.log; false; }
}


package() {
  cd "${_srcdir}"

  make -j1 \
       prefix="${pkgdir}/usr" \
       install

  install -Dm644 COPYING3        "${pkgdir}/usr/share/licenses/${pkgname}/COPYING3"
  install -Dm644 COPYING.RUNTIME "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.RUNTIME"
}