# Contributor: Rod Kay     <charlie5 on #ada at freenode.net>

pkgname=ini_file_manager
pkgver=11
pkgrel=2
pkgdesc="Ini configuration file reader and manipulator package for Ada."

arch=(i686 x86_64)
url=https://sourceforge.net/projects/ini-files
license=(MIT)

depends=(gcc-ada)
makedepends=(gprbuild)

source=(https://sourceforge.net/projects/ini-files/files/ini-files/ini-files-$pkgver.zip
        ini_files-library.gpr)

sha256sums=(224e97dc0f88503c76736dc6c6d7220930ef09404f45c50fc339f19492966774
            16f076f805453ae017f78129246e9ea930a46895af40baf2e1cfcf9996e24fc3)

prepare()
{
   cd "$srcdir/ini-files"

   # Upstream's 'ini_files.gpr' only builds the test programs. Replace it with a library project.
   #
   cp -f "$srcdir/ini_files-library.gpr" ini_files.gpr
}


build() 
{
   cd "$srcdir/ini-files"

   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   gprbuild -p -P ini_files.gpr -XINI_FILES_VERSION=$pkgver \
            -cargs $_ada_flags                              \
            -largs $LDFLAGS
}


package() 
{
   cd "$srcdir/ini-files"

   gprinstall -p -P ini_files.gpr -XINI_FILES_VERSION=$pkgver --prefix="$pkgdir/usr"

   # Install the license, from the header of 'config.ads'.
   #
   install -d "$pkgdir/usr/share/licenses/$pkgname"
   sed -n '/Copyright/,/THE SOFTWARE\./ { s/^-- \{0,2\}//; p }' config.ads > "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}