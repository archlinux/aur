# Contributor: Rod Kay     <charlie5 on #ada at freenode.net>

pkgname=ini_file_manager
pkgver=11
pkgrel=2
pkgdesc="Ini configuration file reader and manipulator package for Ada."

arch=(x86_64)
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


check()
{
   cd "$srcdir/ini-files"

   # Build upstream's test programs against the library from build(), with the same flags, so that it isn't
   # recompiled. prepare() replaced upstream's project, which built them from the library's sources.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   cat > check_tests.gpr <<'EOF'
with "ini_files";
project Check_Tests is
   for Source_Dirs use ("tests");
   for Main use ("rosetta_read_cfg.adb", "rosetta_updt_cfg_reset.adb", "test_config.adb");
   for Object_Dir use "obj-check";
   for Exec_Dir use "tests";
end Check_Tests;
EOF
   gprbuild -p -P check_tests.gpr -XINI_FILES_VERSION=$pkgver -cargs $_ada_flags -largs $LDFLAGS

   cd tests

   # Rosetta Code's "Read a configuration file" task. Its data file has DOS line endings, which GNAT keeps on Linux.
   #
   sed -i 's/\r$//' rosetta_read.cfg
   diff -u - <(./rosetta_read_cfg) <<'EOF'
fullname = Foo Barber
favouritefruit = banana
needspeeling = TRUE
seedsremoved = FALSE
otherfamily = Rhu Barber, Harry Barber
EOF

   # Rosetta Code's "Update a configuration file" task, as far as upstream implements it: disable NEEDSPEELING and
   # set NUMBEROFBANANAS to 1024.
   #
   ./rosetta_updt_cfg_reset update
   diff rosetta_BEFORE_updt.cfg rosetta_updt.cfg > rosetta_updt.diff || true
   diff -u - rosetta_updt.diff <<'EOF'
18c18
< NEEDSPEELING
---
> ; NEEDSPEELING
24c24
< NUMBEROFBANANAS 48
---
> NUMBEROFBANANAS 1024
EOF

   # Reading, replacing values and sections, and the three reactions to bad input. It must run to completion.
   #
   ./test_config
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