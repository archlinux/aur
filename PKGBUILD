# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=ada_spawn
pkgdesc='A simple Ada API to start processes and communicate with them.'
pkgver=27.0w
pkgrel=2
epoch=1

url='https://github.com/AdaCore/spawn'

arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')
options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.

depends=(gtkada)
makedepends=(gprbuild)

_srcdir="spawn-27.0w-20260409-16169-src"

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/spawn-src.tar.gz
        remove_broken_tests_from_Makefile.patch)

sha256sums=(cf0e9085dab1eee49054802de21871eacc63178e19d4bfaaf30a9a8de068617d
            d53fbfe7b65e549c14311d08bd27a4462c548376318e483dd7e5b475d2cf6d97)


prepare()
{
    cd "$srcdir/$_srcdir"

    # Upstream's 'make all' also builds the tests, and their project can't find spawn.gpr unless spawn is already
    # installed. Leave them out; check() builds them.
    #
    patch -Np0 -i "$srcdir/remove_broken_tests_from_Makefile.patch"

    # check_die expects its child's output to be "help", but on exit GNAT's Text_IO ends the line, so on Linux the
    # output is "help" and a line feed.
    #
    sed -i 's/Listener.Output \/= "help"/Listener.Output \/= "help" \& ASCII.LF/' testsuite/spawn/check_die.adb
}


build()
{
    cd "$srcdir/$_srcdir"

    # Pass makepkg's flags. spawn.gpr ignores ADAFLAGS, so use -cargs.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    make all GPRBUILD_FLAGS="-p -j0 -cargs $_ada_flags -largs $LDFLAGS -gargs"

    LIBRARY_TYPE=relocatable \
    gprbuild -P gnat/spawn_glib.gpr -j$(nproc) -cargs $_ada_flags -largs $LDFLAGS -gargs
}


check()
{
    cd "$srcdir/$_srcdir"

    # Build upstream's tests against the static library from build(). Pass the same flags, so that the library isn't
    # recompiled.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    gprbuild -p -j0 -P gnat/tests/spawn_tests.gpr -aP gnat -XSPAWN_LIBRARY_TYPE=static \
             -cargs $_ada_flags -largs $LDFLAGS -gargs

    # Run each test here: upstream's 'make check' runs them in one shell loop, so only the last one's status counts.
    # Leave out check_cmd, which tests Windows' cmd.exe argument quoting and fails elsewhere.
    #
    local _test
    for _test in spawn_test spawn_unexpected wait_all spawn_bad_exe check_die spawn_kill spawn_stty
    do
        echo "== $_test"
        .obj/spawn_test/$_test
    done
}


package()
{
    cd "$srcdir/$_srcdir"

    DESTDIR="$pkgdir" \
    make install

    LIBRARY_TYPE=relocatable \
    gprinstall -p --prefix="$pkgdir/usr" gnat/spawn_glib.gpr

   ## Install the license.
   #
   install -D -m644 \
      LICENSE.txt   \
      $pkgdir/usr/share/licenses/$pkgname/LICENSE.txt
}
