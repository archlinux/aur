# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgbase=gnatcoll-bindings
pkgname=(gnatcoll-gmp
         gnatcoll-iconv
         gnatcoll-lzma
         gnatcoll-omp
         gnatcoll-python
         gnatcoll-readline
         gnatcoll-syslog
         gnatcoll-zlib)
pkgdesc='GNAT Components Collection - Language and library bindings.'
pkgver=27.0w
pkgrel=6
epoch=1

url=https://github.com/AdaCore/gnatcoll-bindings
arch=(x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(gcc-ada gnatcoll-core)
makedepends=(python gprbuild)
checkdepends=(python-e3-testsuite)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gnatcoll-bindings-src.tar.gz
        fix-python3-dont-cache-prefix-during-install.patch
        fix-python3-type_new-refcounts.patch)

sha256sums=(60976319bd461e2fa48b585d92621780d1bbaa16d3b83074e9d076d412d0ae36
            78e6493e38e74d1a2b246de9a50395f07e8d35cb0e7a3694cb62ef2d57d13286
            9663672a29bc0a9b08e8c698387c92d66c36c0db0a445c24c517e36c43dd1f07)

_source_dir=gnatcoll-bindings-27.0w-20260324-16166-src


prepare()
{
    cd $srcdir/$_source_dir

    patch -p0 < $srcdir/fix-python3-dont-cache-prefix-during-install.patch

    # Python class registration released the class dict and bases one time too many, a use-after-free that
    # crashes GNAT Studio at startup about half the time with Python 3.14 (STORAGE_ERROR, s-intman.adb).
    #
    patch -p0 < $srcdir/fix-python3-type_new-refcounts.patch
}


build()
{
    cd $srcdir/$_source_dir
   
    ADA_FLAGS="$CFLAGS"
    ADA_FLAGS="${ADA_FLAGS//-Wformat}"
    ADA_FLAGS="${ADA_FLAGS//-Werror=format-security}"
    ADA_FLAGS="${ADA_FLAGS//-O2}"     # The flags come after the projects' switches. Keep gnatcoll-omp's -O3.

   _gpr_opts="-R -cargs $ADA_FLAGS -fPIC -largs $LDFLAGS"

    cd $srcdir/$_source_dir/python3
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/readline
    python setup.py build --prefix=/usr --accept-gpl --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/iconv
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/gmp
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/lzma
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/omp
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/syslog
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts

    cd $srcdir/$_source_dir/zlib
    python setup.py build --prefix=/usr --gpr-opts $_gpr_opts
}


check()
{
    cd $srcdir/$_source_dir

    # Run upstream's Python binding tests against a temporary install of the binding.
    # The other bindings' test suite needs 'e3.testsuite.process', which e3-testsuite 27 removed, so it can't run.
    #
    local _prefix="$srcdir/check-prefix/usr"
    rm -rf "$srcdir/check-prefix"

    cd $srcdir/$_source_dir/python3
    python setup.py install --prefix="$_prefix"

    cd $srcdir/$_source_dir/python3/tests
    GPR_PROJECT_PATH="$_prefix/share/gpr" ADA_PYTHON_HOME=/usr python testsuite.py --show-error-output
}


_install_license()
{
    cd $srcdir/$_source_dir

    # Install the license.
    #
    install -D -m644     \
       COPYING3          \
       $pkgdir/usr/share/licenses/$pkgname/COPYING3

    # Install the custom license.
    #
    install -D -m644     \
       COPYING.RUNTIME   \
       $pkgdir/usr/share/licenses/$pkgname/COPYING.RUNTIME
}


package_gnatcoll-python()
{
    pkgdesc='GNAT Components Collection - Interface to the python 3 interpreter.'
    license=('GPL-3.0-or-later WITH GCC-exception-3.1' GPL-3.0-or-later)   # 'python_support.c' has no runtime exception.
    depends=(gcc-ada python gnatcoll-core)

    cd $srcdir/$_source_dir/python3
    python setup.py install --prefix=$pkgdir/usr

    # Arch's Python is built with --enable-shared, so the installed project links the shared libpython. setup.py still
    # copies Python's static libpython into the static library directory, where nothing uses it.
    #
    rm "$pkgdir"/usr/lib/gnatcoll_python.static/libpython3.*.a

    _install_license
}


package_gnatcoll-readline()
{
    pkgdesc='GNAT Components Collection - Bindings to readline'
    depends=(gcc-ada readline gnatcoll-core)

    cd $srcdir/$_source_dir/readline
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-iconv()
{
    pkgdesc='GNAT Components Collection - Bindings to Libiconv'
    depends=(gcc-ada gnatcoll-core)   # Uses the glibc iconv.

    cd $srcdir/$_source_dir/iconv
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-gmp()
{
    pkgdesc='GNAT Components Collection - Bindings to GMP'
    license=('GPL-3.0-or-later WITH GCC-exception-3.1' GPL-2.0-or-later)   # 'gmp_support.c' and friends are GPL-2.0-or-later.
    depends=(gcc-ada gmp gnatcoll-core)

    cd $srcdir/$_source_dir/gmp
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-lzma()
{
    pkgdesc='GNAT Components Collection - Bindings to LZMA'
    depends=(gcc-ada xz gnatcoll-core)

    cd $srcdir/$_source_dir/lzma
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-omp()
{
    pkgdesc='GNAT Components Collection - Bindings to OpenMP'
    depends=(gcc-ada gnatcoll-core)

    cd $srcdir/$_source_dir/omp
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-syslog()
{
    pkgdesc='GNAT Components Collection - Bindings to the Syslog the system logger on Unix systems.'
    depends=(gcc-ada gnatcoll-core)   # Uses the glibc syslog API.

    cd $srcdir/$_source_dir/syslog
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}


package_gnatcoll-zlib()
{
    pkgdesc='GNAT Components Collection - Bindings to Zlib.'
    depends=(gcc-ada zlib gnatcoll-core)

    cd $srcdir/$_source_dir/zlib
    python setup.py install --prefix=$pkgdir/usr

    _install_license
}