# Maintainer: Rod Kay     <rodakay5 at gmail.com>

pkgname=parse_args
pkgver=0.9.1
pkgrel=2
pkgdesc="An Ada 2012 package that provides simple command-line argument parsing."

arch=(x86_64)
url=https://github.com/jhumphry/parse_args
license=(ISC)

depends=(gcc-ada)
makedepends=(gprbuild)
options=(!lto)   # The static library would otherwise ship slim LTO objects, which makepkg strips.

_commit=8b2e575ef44bad0050e2f954a5b847b5b49fdb09   # Upstream has not tagged 0.9.1; this is the commit that bumped the version.

source=($pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz)

sha256sums=('2d7b3cb53a07e183e509ea709e13d27793a319d5b30a6e4c1e187b9e0317426f')

prepare()
{
  cd $srcdir/parse_args-$_commit

  # Upstream's 'parse_args.gpr' expects the config project that Alire generates at build time.
  # Provide an equivalent so that the project can be built without Alire.
  #
  mkdir -p config

  cat > config/parse_args_config.gpr <<EOF
abstract project Parse_Args_Config is
   Crate_Version         := "$pkgver";
   Crate_Name            := "parse_args";
   Build_Profile         := "release";
   Ada_Compiler_Switches := ("-O3", "-gnatn");
end Parse_Args_Config;
EOF
}


build() 
{
  cd $srcdir/parse_args-$_commit

  # Pass makepkg's flags, without -O2: they come after the project's -O3. Nothing is linked, so LDFLAGS isn't needed.
  #
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"
  _ada_flags="${_ada_flags//-O2}"

  gprbuild -P parse_args.gpr -cargs $_ada_flags -gargs
}


package() 
{
  cd $srcdir/parse_args-$_commit

  gprinstall --prefix="$pkgdir/usr"   \
             --create-missing-dirs    \
              -P parse_args.gpr

  # Install the license.
  #
  install -D -m644     \
     "LICENSE"         \
     "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
