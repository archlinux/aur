# Maintainer:  Rod Kay <rodakay5 at gmail dot com>
# Contributor: Pierre-Marie de Rodat <pmderodat on #ada at freenode.net>

pkgname=libadalang-tools
pkgdesc='Libadalang-based tools for Ada: gnatpp, gnatmetric and gnatstub.'
pkgver=27.0w
pkgrel=3
epoch=1

url='https://github.com/AdaCore/libadalang-tools'
arch=(x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')

options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada libadalang templates_parser vss-text)
makedepends=(gprbuild gpr which)
checkdepends=(python-e3-testsuite)

_srcdir="libadalang-tools-27.0w-20260324-16542-src"

source=("https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/libadalang-tools-src.tar.gz")
sha256sums=('95e6406e33f34eb49451f40bda36f24cdfc4950ada917db645f54727ca8d74cf')


build() {
  cd "$srcdir/$_srcdir"

  export BUILD_MODE=prod

  # Pass makepkg's flags, through the Makefile's gprbuild command. Strip -O2: the flags come after the prod mode's
  # -Ofast. 'bin' re-checks the library project, so both steps need the same flags.
  #
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"
  _ada_flags="${_ada_flags//-O2}"
  local _gprbuild="gprbuild -v -k -p -j\$(PROCESSORS) \$(RELOCATE_BUILD) -cargs $_ada_flags -largs $LDFLAGS -gargs"

  LIBRARY_TYPE=relocatable make lib GPRBUILD="$_gprbuild"
  LIBRARY_TYPE=relocatable make bin GPRBUILD="$_gprbuild"
}


check() {
  cd "$srcdir/$_srcdir"

  export BUILD_MODE=prod

  # Build the test drivers with the same flags as build(), so that the library isn't recompiled.
  #
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"
  _ada_flags="${_ada_flags//-O2}"
  local _gprbuild="gprbuild -v -k -p -j\$(PROCESSORS) \$(RELOCATE_BUILD) -cargs $_ada_flags -largs $LDFLAGS -gargs"

  LIBRARY_TYPE=relocatable make testsuite_drivers GPRBUILD="$_gprbuild"

  # Run upstream's tests on the tools just built. 'testsuite.py' always exits with success, so check its report.
  #
  bin/utils-var_length_ints-test
  PATH="$PWD/bin:$PATH" python testsuite/testsuite.py --show-error-output --output-dir="$srcdir/testsuite-out"
  e3-testsuite-report --failure-exit-code=1 "$srcdir/testsuite-out/new"
}

package() {
  cd "$srcdir/$_srcdir"

  export DESTDIR="$pkgdir/usr"
  export BUILD_MODE=prod

  LIBRARY_TYPE=relocatable make install-lib

  # Install the tools. 'make install-bin-strip' copies all of bin/, which includes a unit-test driver, and strips the
  # programs itself, so makepkg can't split their debug information into the debug package.
  #
  install -Dm755 bin/{gnatpp,gnatmetric,gnatstub} -t "$pkgdir/usr/bin"

  # Install the license.
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
