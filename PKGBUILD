# Maintainer:  charlie5 on #ada @ libera irc

# Commented out lines are problematic and will be addressed in a future PKGBUILD release.

pkgname=kazakov_simple_components
pkgver=4.83
pkgrel=5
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
        LICENSE
        fix-generic_discrete_map-double-finalize.patch
        fix-single_file-create-ignores-parameters.patch)
sha256sums=('cb373e350e299037d728532a503ce825f0b974a4783b46529e3b383d0af9d8f4'
            '3718d08bc7d42a49e6ce06d6d942f4e310e0db3c4336de1c9fd91dc6c3711615'
            'af66c1158a17b2f2e9277ac7392bafb993403449a194c57f970e2e213cc41db4'
            'e69a2bb32ee420e75dc9be35a149fb67e53f24a4b8111c470e082eed1221432f')

export Target_OS=Linux
   
   
prepare()
{
   cd "$srcdir"

   # Fixes for two upstream bugs that the tests found: a discrete map that shares its data frees it too early, and
   # Persistent.Single_File.Create returns a storage that was never opened. Each patch describes its bug.
   #
   patch -Np1 -i fix-generic_discrete_map-double-finalize.patch
   patch -Np1 -i fix-single_file-create-ignores-parameters.patch
}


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




check()
{
   cd "$srcdir"

   # Build a selection of upstream's tests, with the same flags as build(), so that nothing that it built is compiled
   # again. Left out: the code generators; the tests that need a network, a second process or input; the slow and the
   # performance tests.
   #
   local _strings_edit_tests=(test_base64 test_chacha20 test_dn test_iso_8601 test_iso_8859_{2..10} test_itu_t61
                              test_koi8 test_macos_roman test_oid test_radix50 test_rfc_3897 test_strings_edit
                              test_string_streams test_utf8 test_windows_125{0..8})
   local _components_tests=(test_approximations test_association test_block_streams test_b_trees test_cubic_spline
                            test_generic_indefinite_sets test_generic_maps test_generic_sets test_graphs test_handles
                            test_linked_lists test_lock_free_fifo test_parser_stream_io test_persistent_memory_pool
                            test_persistent_storage test_persistent_streams test_pipe_streams test_sequencer
                            test_single_file_persistence test_stack test_storage_streams test_string_streams
                            test_transactional_blocking_files test_unbounded_integers test_unbounded_rationals
                            test_utf8_tables)

   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   _gprbuild() { gprbuild "$@" -cargs:Ada $_ada_flags -cargs:C $CFLAGS -gargs; }

   _gprbuild -P test_strings_edit/strings_edit-test.gpr "${_strings_edit_tests[@]/%/.adb}"
   _gprbuild -P test_tables/tables-test.gpr             test_tables.adb
   _gprbuild -P test_components/components-tests.gpr    "${_components_tests[@]/%/.adb}"

   # test_ieee_754 checks for an overflow by calling a function of a Pure package and ignoring its result. Ada lets the
   # optimizer drop such a call (RM 10.2.1(18)), and -O2 does, so build that test without optimization.
   #
   gprbuild -P test_components/components-tests.gpr test_ieee_754.adb -cargs:Ada $_ada_flags -O0 -gargs
   _components_tests+=(test_ieee_754)

   # The tests report a failure by printing the exception, and still exit with success, so check their output too.
   #
   local _test _failed=0
   for _test in "${_strings_edit_tests[@]/#/test_strings_edit/}" \
                test_tables/test_tables                         \
                "${_components_tests[@]/#/test_components/}"
   do
      if ! (cd "${_test%/*}" && timeout 120 "./${_test##*/}" < /dev/null > "${_test##*/}.out" 2>&1) \
         || grep -aqE '^Error *:|raised [A-Z_][A-Z_.]* ' "$_test.out"
      then
         echo "FAILED: $_test"
         tail -n 20 "$_test.out" | cat -v
         _failed=1
      fi
   done
   (( _failed == 0 ))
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
