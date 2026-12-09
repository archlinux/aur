# Maintainer:  charlie5 on #ada @ libera irc
# Contributor: Julian Leyh <julian@vgai.de>

pkgname=sphinxcontrib-adadomain
pkgver=27.0
pkgrel=1
pkgdesc="Adds Ada domain support to Sphinx."

arch=(any)
url=https://github.com/AdaCore/sphinxcontrib-adadomain
license=(BSD-2-Clause)
depends=(python-sphinx)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=('libadalang: for the subprogram directives (ada:procedure, ada:function and their generic forms)')

source=("git+$url.git#commit=4ccd3645ed4428a5d33eb53acf64707df78f8308"   # Branch release/27.0.
        fix-desc_name-rawsource.patch
        fix-subprograms-without-libadalang.patch
        fix-namespace-package.patch)
sha256sums=(SKIP
            '7f76590184ea2dfac3ae2848f0d3a408d5196f9ef930e71dd074d464013aa797'
            '37ebeaeaa34ad8aa5640114dbe26658e5d52532bc5f6c7c5323ab9522e498908'
            '51368917f324daf5961e5b1e56503286c927ba760844b12a02320d2d9052176d')


prepare()
{
  cd "$srcdir/$pkgname"

  # Fixes for three upstream bugs. Two abort Sphinx: current Docutils rejects the extension's nodes, and subprogram
  # directives fail with a NameError when libadalang isn't installed. The third makes the wheel install
  # sphinxcontrib/__init__.py, which would turn the namespace that all sphinxcontrib-* packages share into a regular
  # package that needs pkg_resources. Each patch describes its bug.
  #
  patch -Np1 -i "$srcdir/fix-desc_name-rawsource.patch"
  patch -Np1 -i "$srcdir/fix-subprograms-without-libadalang.patch"
  patch -Np1 -i "$srcdir/fix-namespace-package.patch"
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

.. ada:generic-package:: Pkg.Gen_Package

    :Formals:
        .. ada:type:: type F
            :package: Pkg.Gen_Package

.. ada:generic-package-instantiation:: package Int_Gen is new Gen_Package
    :package: Pkg

.. ada:generic-subp-instantiation:: function Int_Identity is new Identity
    :package: Pkg

.. ada:package:: Pkg.Nested_Package

    See :ada:ref:`Singleton`, :ada:ref:`Int_Gen` and :ada:type:`T`.
EOF

  local _site
  _site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  _sphinx() { PYTHONPATH="$_t/no-lal:$_t/root$_site" sphinx-build -q -b html "$_t/doc" "$_t/html" "$@"; }

  [[ ! -e "$_t/root$_site/sphinxcontrib/__init__.py" ]] || { echo "The wheel ships sphinxcontrib/__init__.py"; false; }

  _sphinx -W

  local _id
  for _id in Pkg.T Pkg.Singleton Pkg.Froob Pkg.Gen_Package.F Pkg.Int_Gen Pkg.Int_Identity
  do
    grep -qF "id=\"$_id\"" "$_t/html/index.html" || { echo "Not documented: $_id"; false; }
  done
  for _id in Pkg.T Pkg.Singleton Pkg.Int_Gen
  do
    grep -qF "<a class=\"reference internal\" href=\"#$_id\"" "$_t/html/index.html" ||
      { echo "Unresolved reference: $_id"; false; }
  done

  # Without libadalang, a subprogram directive must give an error, not abort the build.
  #
  printf '%s\n' '' '.. ada:procedure:: procedure Foo (X : Standard.Integer)' '    :package: Pkg' >> "$_t/doc/index.rst"
  _sphinx -E 2> "$_t/no-lal.log"
  grep -q 'ada:procedure, ada:function and their generic forms need libadalang' "$_t/no-lal.log" ||
    { cat "$_t/no-lal.log"; false; }
}


package()
{
  cd $srcdir/$pkgname

  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
