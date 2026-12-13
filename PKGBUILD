# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=smrunner
pkgver=0.2.0
pkgrel=1
pkgdesc="Tests of SourceMod plugins and extensions without a game server, in SourceMod's own logic library and SourcePawn VM"
arch=(x86_64)
url="https://github.com/davenonymous/sm-runner"
# smrunner: GPL 3.0 with SourceMod's exceptions, which its authors grant for its code
# (LICENSE.txt). Built from SourceMod's sources: its logic library (GPL 3.0 with SourceMod's
# exceptions), SourcePawn's VM (GPL 3.0 or later), AMTL (BSD 3-clause), SourceHook's headers of
# Metamod:Source (zlib licence) and the MD5 code of the VM (RSA).
license=(
  GPL-3.0-only
  LicenseRef-smrunner-exception
  LicenseRef-SourceMod-exception
  GPL-3.0-or-later
  BSD-3-Clause
  Zlib
  RSA-MD
)
# The 32-bit runner (smrunner) and the 64-bit one (smrunner64), with the system's zlib, and its
# libcurl in the SteamWorks stand-in. SourceMod's configs, gamedata, translations, stock plugins and
# the stock extensions that load without the engine come from the installed SourceMod, of the
# branch the logic library is built from; every test has those extensions, so their libraries,
# which are optional for SourceMod, are needed: libmaxminddb of GeoIP and PCRE2 of regex.
depends=(
  curl
  glibc
  lib32-curl
  lib32-gcc-libs
  lib32-glibc
  lib32-libmaxminddb
  lib32-pcre2
  lib32-zlib
  libgcc
  libmaxminddb
  libstdc++
  pcre2
  'sourcemod>=1.12'
  'sourcemod<1.13'
  zlib
)
# SourceMod's and Metamod:Source's sources, of the installed builds
makedepends=(ambuild clang metamod-source-src nlohmann-json python sourcemod-src)
# The self tests compile with SourceMod's compiler, SourceMod's include files and SteamWorks', and
# the SteamWorks suites start a local HTTP server
checkdepends=(python sourcemod-scripting sourcemod-steamworks)
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  smrunner-system-libraries.patch
  smrunner-sandbox-links.patch
  sourcepawn-configure-version.patch
  geoip-test-database.py
)
sha512sums=('908329daf023be387ce66e749c8d5295791cfbe432bfa0153f1f0fbbae387b6f4b3c086f8bfd4b454e02937d37692905072c49caf480b40de4ba9585282c0004'
  '86841393adb892ab38789efe12fcc5d9b42e3e5588e058d23e40b335eff21f310324f94c43058214e0b635c5b112e196c13aa11466d3636035a002ddaf8226d1'
  '11c211d5373a521899e96d4dac5d4f7365985672ec9189b3f55d9abd4add2b847edfb75ea5931da3c6ae851fdc8b25a6978ffc55334b5b64b409245c1909b8ea'
  '3416b0d29c951a9a29ab0576f9e14ca2797674d26fb6c1a494bdfacd72eb8e82342f7fb0fef9d40f2c5d9de59ee9b89b58884356dda7af99fb7ea024e3f622cd'
  '13acb13b388882451866a3caef9c1a2a6fc04f17ce08532b30f16aae2cd9fee2d99b480ed7fa6298b1f8dd3bdb0fce5265d06a5438739cab4fc9e200a489de4e')
b2sums=('10c899a8c9ab189db7f233c11417850dc398b2bbfc9a653c5ee315ead4190d6e2a7cb4ba783b412144d643ae879e1bbe14a917f7c2ca05dc90e9306243cb6edf'
  'e3eaed89ebb7ec61b32290ffb0455eca54643f812d6092044725abb218201f035e0ccb11eed943c28c15193758f3a52b68a0481137b788eafef84fa5a8d26fc3'
  'eac4898080a9a6896203b470069b36b6042f6456c461227938fd595bc66a8a67629ef48a91014007d68e3cdc063f32a2ae3603ff199b78a538866cd02a6968be'
  'd064e37d22a3eafe684ad024c4f85fc1315971c98d9a0ca2e9709c3b0cc58fd155fd7340d9a3d88630a3d185eb1bd69d418907f0932c170f86adebe0d7455c72'
  '0de2f8e13ee561077b3dc18ce173a634c9120f5c332b3e1b751f9ba5d66a855b9cfe52c50590e085eaa7a08e7e8afda737422fddf593e052fe3288b049a77b68')

prepare() {
  # A copy of SourceMod's sources, the installed build's, which are read-only in sourcemod-src:
  # smrunner changes SourcePawn's VM
  cp -R /usr/src/sourcemod "$srcdir/sourcemod"
  cd "$srcdir/sourcemod/sourcepawn" || exit
  # SourcePawn's own build with SourceMod's AMTL, where its submodule would be: the build refuses
  # folders outside SourcePawn's
  mkdir third_party
  ln -s ../../public/amtl third_party/amtl
  # SourcePawn's configure.py compares AMBuild's version with AMBuild's own Version rather than
  # pkg_resources, which setuptools no longer has
  # upstream: backport alliedmodders/sourcepawn@f58b7655
  patch -Np1 -i "$srcdir/sourcepawn-configure-version.patch"
  # smrunner's changes of the VM, which it ships: the runner is told when a native is bound again,
  # and reads the local variables of plugins for its breakpoints
  local _patch
  for _patch in "$srcdir/sm-runner-$pkgver"/packages/patches/sourcepawn-*.patch; do
    # upstream: none, smrunner's own VM
    patch -Np1 -i "$_patch"
  done

  cd "$srcdir/sm-runner-$pkgver" || exit
  # The system's libcurl and zlib, with its nlohmann/json, instead of the static libraries of vcpkg
  # and SourcePawn's zlib (--system-libraries)
  # upstream: none, still to be proposed
  patch -Np1 -i "$srcdir/smrunner-system-libraries.patch"
  # The sandbox of each test links SourceMod's files that are symbolic links rather than copying
  # them: our SourceMod's GeoIP database is a link to geoipupdate's, 50 MB, which every test copied,
  # and which every test failed on while geoipupdate isn't installed
  # upstream: none, still to be proposed
  patch -Np1 -i "$srcdir/smrunner-sandbox-links.patch"
}

build() {
  # Clang, like SourceMod's builds; position-independent code, which SourcePawn only builds for
  # x86_64, so the 32-bit VM has no text relocations
  export CC=clang CXX=clang++
  CFLAGS+=" -fPIC"

  # SourcePawn: the VM, which smrunner loads (libsourcepawn.so). Its own build has every part of
  # SourcePawn, with an unused variable in the compiler, which clang 23 reports and -Werror would
  # turn into an error; the warning stays.
  mkdir -p "$srcdir/build-sourcepawn"
  cd "$srcdir/build-sourcepawn" || exit
  CXXFLAGS="$CXXFLAGS -Wno-error=unused-but-set-variable" \
    python "$srcdir/sourcemod/sourcepawn/configure.py" --enable-optimize --targets=x86,x86_64
  ambuild

  # SourceMod's logic library, the runners, the stand-ins of the game's libraries and the SteamWorks
  # stand-in, against the installed Metamod:Source's sources for SourceHook's headers
  mkdir -p "$srcdir/build-smrunner"
  cd "$srcdir/build-smrunner" || exit
  python "$srcdir/sm-runner-$pkgver/configure.py" --enable-optimize --targets=x86,x86_64 \
    --sm-path="$srcdir/sourcemod" --mms-path=/usr/src/metamod-source \
    --sp-build="$srcdir/build-sourcepawn" --system-libraries
  ambuild
}

# The runners' folder below $1 as upstream's archive lays it out (bin/, lib/x86/, lib/x64/,
# share/): they find the rest relative to bin/. SourceMod's files are links to the installed
# SourceMod's, which the sandbox of each test copies or links like files.
_install_runner() {
  local _root="$1/usr/lib/$pkgname" _build="$srcdir/build-smrunner/packages"
  local _sm=/usr/lib/sourcemod/addons/sourcemod
  install -Dm755 "$_build/runner/smrunner/linux-x86/smrunner" "$_root/bin/smrunner"
  install -Dm755 "$_build/runner/smrunner/linux-x86_64/smrunner" "$_root/bin/smrunner64"

  local _arch _from _to _name
  for _arch in x86:x86 x86_64:x64; do
    _from="linux-${_arch%%:*}" _to="$_root/lib/${_arch##*:}"
    install -Dm755 -t "$_to" "$_build/logic/sourcemod.logic/$_from/sourcemod.logic.so" \
      "$srcdir/build-sourcepawn/libsourcepawn/$_from/libsourcepawn.so" \
      "$_build/steamworks/SteamWorks.ext/$_from/SteamWorks.ext.so" \
      "$_build/runner/server_srv/$_from/server_srv.so" "$_build/runner/engine_srv/$_from/engine_srv.so"
    # The stock extensions every sandbox gets, those that work without the engine, as upstream's
    install -d "$_to/extensions"
    for _name in clientprefs dbi.sqlite geoip regex topmenus; do
      if [[ "$_to" == */x64 ]]; then
        ln -s "$_sm/extensions/x64/$_name.ext.so" "$_to/extensions/"
      else
        ln -s "$_sm/extensions/$_name.ext.so" "$_to/extensions/"
      fi
    done
  done

  # SourceMod's configs, gamedata, translations, cfg files and stock plugins, and the include files
  # of smrunner's test API
  local _share="$_root/share/sourcemod" _plugin
  install -d "$_share/plugins"
  for _name in configs gamedata translations; do
    ln -s "$_sm/$_name" "$_share/$_name"
  done
  ln -s /usr/lib/sourcemod/cfg/sourcemod "$_share/cfg"
  for _plugin in "$_sm"/plugins/*.smx "$_sm"/plugins/disabled/*.smx; do
    ln -s "$_plugin" "$_share/plugins/"
  done
  install -Dm644 -t "$_root/share/include" "$srcdir/sm-runner-$pkgver"/scripting/include/*.inc
}

check() {
  _install_runner "$srcdir/check-root"
  local _runner="$srcdir/check-root/usr/lib/$pkgname/bin" _sm=/usr/lib/sourcemod/addons/sourcemod

  # SourceMod's configs with a GeoIP database for the test of its extension, which looks up 8.8.8.8
  # (geoip-test-database.py), instead of the link to geoipupdate's, which the build has none of
  local _configs="$srcdir/check-root/usr/lib/$pkgname/share/sourcemod/configs" _entry
  rm "$_configs"
  mkdir -p "$_configs/geoip"
  for _entry in "$_sm/configs"/*; do
    [[ "${_entry##*/}" == geoip ]] || ln -s "$_entry" "$_configs/"
  done
  python "$srcdir/geoip-test-database.py" "$_configs/geoip/GeoIP-Test.mmdb"

  # The self tests and the examples compiled as upstream's CI does, in the folder its run.sh expects:
  # the plugins as in the source tree, their sources in sources/. Without the JSON example, which
  # needs SMJansson (see below).
  local _work="$srcdir/check" _source _plugin
  mkdir -p "$_work/sources"
  cd "$srcdir/sm-runner-$pkgver" || exit
  while IFS= read -r -d '' _source; do
    _plugin="$_work/${_source%.sp}.smx"
    mkdir -p "${_plugin%/*}"
    spcomp64 -i "$_sm/scripting/include" -i scripting/include "$_source" -o "$_plugin" >/dev/null
  done < <(find tests examples -name '*.sp' -not -path 'examples/json-status/*' -print0)
  cp -R tests examples "$_work/sources/"
  # Without the two runs that need SMJansson (deps/smjansson/), the JSON example's suite and a run of
  # it: sourcemod-smjansson's check() runs SMJansson's own tests with smrunner, which then couldn't
  # check with SMJansson in turn, as each would need the other built first. ${runner} is run.sh's,
  # matched as it's written there.
  # shellcheck disable=SC2016
  sed -e '/^"${runner}" run examples\/json-status\/json-status.smx --extensions deps\/smjansson \\$/,+1d' \
    -e '/^suite examples\/json-status\/test_json_status.smx .* \\$/,+1d' tests/run.sh >"$_work/run.sh"
  if grep -v '^#' "$_work/run.sh" | grep -q smjansson; then
    echo 'smrunner: run.sh runs SMJansson in more places than check() leaves out' >&2
    return 1
  fi

  sh "$_work/run.sh" "$_runner/smrunner"
  sh "$_work/run.sh" "$_runner/smrunner64"
}

package() {
  _install_runner "$pkgdir"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/bin/smrunner" "$pkgdir/usr/bin/smrunner"
  ln -s "/usr/lib/$pkgname/bin/smrunner64" "$pkgdir/usr/bin/smrunner64"
  # The include files also with SourceMod's, which spcomp finds without -i, as SMJansson's
  local _include
  install -d "$pkgdir/usr/lib/sourcemod/addons/sourcemod/scripting/include"
  for _include in "$pkgdir/usr/lib/$pkgname/share/include"/*.inc; do
    ln -s "/usr/lib/$pkgname/share/include/${_include##*/}" \
      "$pkgdir/usr/lib/sourcemod/addons/sourcemod/scripting/include/"
  done

  cd "$srcdir/sm-runner-$pkgver" || exit
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  cp -R --no-preserve=ownership docs examples "$pkgdir/usr/share/doc/$pkgname/"

  # smrunner's licence with the exceptions and the GPL texts it refers to; SourceMod's, SourcePawn's,
  # AMTL's (in each of its files), Metamod:Source's for SourceHook, and RSA's of the VM's MD5 code
  local _licenses="$pkgdir/usr/share/licenses/$pkgname" _sm="$srcdir/sourcemod"
  install -Dm644 LICENSE.txt licenses/GPLv{2,3}.txt -t "$_licenses"
  install -Dm644 "$_sm/licenses/LICENSE.txt" "$_licenses/SourceMod.txt"
  install -Dm644 "$_sm/sourcepawn/LICENSE.txt" "$_licenses/SourcePawn.txt"
  sed -n 3,28p "$_sm/public/amtl/amtl/am-string.h" | sed 's|^// \?||' |
    install -Dm644 /dev/stdin "$_licenses/AMTL.txt"
  install -Dm644 /usr/src/metamod-source/LICENSE.txt "$_licenses/Metamod-Source.txt"
  sed -n '/Copyright (C) 1991-2, RSA Data Security/,/documentation and\/or software\./p' \
    "$_sm/sourcepawn/vm/md5/md5.cpp" | install -Dm644 /dev/stdin "$_licenses/RSA-MD.txt"
}
