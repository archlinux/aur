# Maintainer:  charlie5 on #ada @ libera irc

# Commented out lines are problematic and will be addressed in a future PKGBUILD release.

pkgname=kazakov_simple_components
pkgver=4.83
pkgrel=4
pkgdesc="A set of low-level Ada components by Dmitri Kazakov."
arch=(x86_64)
url=https://www.dmitry-kazakov.de/ada/components.htm
license=('GPL-2.0-or-later WITH GNAT-exception')

depends=(gcc-ada gnutls openssl unixodbc)
optdepends=('julia: for the Julia bindings'
            'python: for the Python bindings')
makedepends=(gprbuild)
options=(!lto)   # The installed objects would otherwise be slim LTO objects, which makepkg strips.

source=(https://www.dmitry-kazakov.de/ada/components_${pkgver/./_}.tgz
        LICENSE)
sha256sums=('cb373e350e299037d728532a503ce825f0b974a4783b46529e3b383d0af9d8f4'
            '3718d08bc7d42a49e6ce06d6d942f4e310e0db3c4336de1c9fd91dc6c3711615')

export Target_OS=Linux
   
   
build()
{
   cd "$srcdir"

   # Pass makepkg's flags to every project. Upstream's default 'Debug' mode sets no -O level, so they bring -O2.
   # Nothing is linked, so LDFLAGS isn't needed.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   _gprbuild() { gprbuild "$@" -cargs:Ada $_ada_flags -cargs:C $CFLAGS -gargs; }

   _gprbuild -P strings_edit.gpr
   _gprbuild -P tables.gpr
   _gprbuild -P xpm/xpm_parser.gpr
   
   _gprbuild -P odbc/odbc.gpr

   _gprbuild -P components.gpr
   _gprbuild -P components-sqlite.gpr
   _gprbuild -P components-python.gpr
   _gprbuild -P components-openssl.gpr
   _gprbuild -P components-odbc.gpr
   _gprbuild -P components-ntp.gpr
   _gprbuild -P components-julia.gpr
   #   gprbuild -P components-json.gpr
   _gprbuild -P components-gnutls.gpr
   
   #   gprbuild -P components-gnade.gpr

   _gprbuild -P components-connections_server.gpr
   _gprbuild -P components-connections_server-smtp.gpr
   _gprbuild -P components-connections_server-secure.gpr
   _gprbuild -P components-connections_server-openssl.gpr
   _gprbuild -P components-connections_server-mqtt.gpr
   _gprbuild -P components-connections_server-modbus.gpr
   _gprbuild -P components-connections_server-ldap.gpr
   _gprbuild -P components-connections_server-http_server.gpr
   _gprbuild -P components-connections_server-http_server-sqlite_browser.gpr
   _gprbuild -P components-connections_server-elv_max_cube.gpr
   
   #   gprbuild -P components-apq.gpr
}




_install_gpr()
{
   
   gprinstall -p --prefix="$pkgdir/usr" --sources-subdir="include/kazakov" --lib-subdir="lib/kazakov"   -P "$1"
}



package()
{
   cd "$srcdir"

   
   _install_gpr strings_edit.gpr
   _install_gpr tables.gpr
   _install_gpr xpm/xpm_parser.gpr
   
   #   gprinstall -p --prefix="$pkgdir/usr" -P odbc/odbc.gpr

   _install_gpr components.gpr
   _install_gpr components-sqlite.gpr
   _install_gpr components-python.gpr
   _install_gpr components-openssl.gpr
   _install_gpr components-odbc.gpr
   _install_gpr components-ntp.gpr
   _install_gpr components-julia.gpr
#      _install_gpr components-json.gpr
   _install_gpr components-gnutls.gpr
   
   #   gprbuild -P components-gnade.gpr

   _install_gpr components-connections_server.gpr
   _install_gpr components-connections_server-smtp.gpr
   _install_gpr components-connections_server-secure.gpr
   _install_gpr components-connections_server-openssl.gpr
   _install_gpr components-connections_server-mqtt.gpr
   _install_gpr components-connections_server-modbus.gpr
   _install_gpr components-connections_server-ldap.gpr
   _install_gpr components-connections_server-http_server.gpr
   _install_gpr components-connections_server-http_server-sqlite_browser.gpr
   _install_gpr components-connections_server-elv_max_cube.gpr

   # Remove the build directory from the installed project's linker options. The libraries are found in /usr/lib.
   #
   sed -i "s|\"-L$srcdir/[^\"]*\", ||g" "$pkgdir/usr/share/gpr/components-odbc.gpr"

   #   gprbuild -P components-apq.gpr


   # Install the license.
   install -D -m644 \
      "LICENSE"     \
      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
