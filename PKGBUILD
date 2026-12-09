# Maintainer:  charlie5 on #ada @ libera irc
# Contributor: Julian Leyh <julian@vgai.de>

pkgname=sphinxcontrib-adadomain
pkgver=26.1
pkgrel=3
pkgdesc="Adds Ada domain support to Sphinx."

arch=(any)
url=https://github.com/AdaCore/sphinxcontrib-adadomain
license=(BSD-2-Clause)
depends=(python-sphinx)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=('libadalang: for the ada:procedure and ada:function directives')

source=("git+$url.git#commit=9edb4cb25f76a5d7e489013e5e8264dc14e541d4"   # Branch 26.1.
        fix-desc_name-rawsource.patch
        fix-subprograms-without-libadalang.patch)
sha256sums=(SKIP
            '98878c363d1448d636f95ea3644c1e3819d20a021d2a11931db9a3f5f6108e62'
            'dd976bfc5c7bc3e1e91670436e9ee312302cd878cdceb1cf826044fbd1323286')


prepare()
{
  cd "$srcdir/$pkgname"

  # Fixes for two upstream bugs that abort Sphinx: current Docutils rejects the extension's nodes, and subprogram
  # directives fail with a NameError when libadalang isn't installed. Each patch describes its bug.
  #
  patch -Np1 -i "$srcdir/fix-desc_name-rawsource.patch"
  patch -Np1 -i "$srcdir/fix-subprograms-without-libadalang.patch"
}


build()
{
  cd $srcdir/$pkgname

  python -m build --wheel --no-isolation
}


check()
{
  cd "$srcdir/$pkgname"

  # Upstream's testsuite and example need libadalang, which is optional, and the testsuite also needs
  # python-e3-testsuite. So build a small document with the extension from the wheel, treating warnings as errors,
  # and check that it documents each kind of declaration that works without libadalang, and resolves references.
  # A blocking module hides libadalang, in case it is installed, so that the result doesn't depend on it.
  #
  local _t="$srcdir/check"
  rm -rf "$_t"
  mkdir -p "$_t/doc" "$_t/no-lal/libadalang"
  python -m installer --destdir="$_t/root" dist/*.whl
  echo 'raise ImportError("libadalang is hidden for check()")' > "$_t/no-lal/libadalang/__init__.py"
  echo "extensions = ['sphinxcontrib.adadomain']" > "$_t/doc/conf.py"

  cat > "$_t/doc/index.rst" << 'EOF'
Pkg
===

.. ada:set_package:: Pkg

.. ada:type:: type T
    :package: Pkg

    :component Standard.Integer A:
        The first component.

    .. ada:object:: Singleton : T
        :package: Pkg

        :objtype: Pkg.T

.. ada:exception:: Froob
    :package: Pkg

    Raised for :ada:ref:`T`.

.. ada:generic_package:: Pkg.Gen_Package

    :Formals:
        .. ada:type:: type F
            :package: Pkg.Gen_Package

.. ada:package:: Pkg.Nested_Package

    See :ada:ref:`Singleton` and :ada:type:`T`.
EOF

  local _site
  _site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  _sphinx() { PYTHONPATH="$_t/no-lal:$_t/root$_site" sphinx-build -q -b html "$_t/doc" "$_t/html" "$@"; }

  _sphinx -W

  local _id
  for _id in Pkg.T Pkg.Singleton Pkg.Froob Pkg.Gen_Package.F
  do
    grep -qF "id=\"$_id\"" "$_t/html/index.html" || { echo "Not documented: $_id"; false; }
  done
  for _id in Pkg.T Pkg.Singleton
  do
    grep -qF "<a class=\"reference internal\" href=\"#$_id\"" "$_t/html/index.html" ||
      { echo "Unresolved reference: $_id"; false; }
  done

  # Without libadalang, a subprogram directive must give an error, not abort the build.
  #
  printf '%s\n' '' '.. ada:procedure:: procedure Foo (X : Standard.Integer)' '    :package: Pkg' >> "$_t/doc/index.rst"
  _sphinx -E 2> "$_t/no-lal.log"
  grep -q 'ada:procedure and ada:function need libadalang' "$_t/no-lal.log" || { cat "$_t/no-lal.log"; false; }
}


package()
{
  cd $srcdir/$pkgname

  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
