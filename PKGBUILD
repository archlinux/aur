# Maintainer: Michal Lurie <Michal.Lurie@gmail.com>

pkgname=incplot
pkgver=1.0.4
pkgrel=1
pkgdesc='CLI tool for drawing great looking plots in the terminal and in HTML focused on user ergonomics and simplicity'
arch=(x86_64)
url=https://github.com/InCom-0/incplot
license=('MIT')
depends=(
  harfbuzz
  sqlite
  libarchive
  fontconfig
  woff2
  xxhash
  zlib
  cpr
)
makedepends=(
  cmake
  git
  ninja
  'argparse>=3.2'clear
  'indicators>=2.3'
  'magic_enum>=0.9.7'
  nlohmann-json
  unordered_dense
  mdspan
)
source=(
  "git+https://github.com/InCom-0/incplot.git#tag=84a6dce3726d8fe5425e7f2892041f4df6688b0b"

  "git+https://github.com/InCom-0/incplot-lib.git#tag=326d60d3f669da10e5e4030083e46de43799933a"
  "git+https://github.com/InCom-0/incstd.git#tag=06ffc9be4e88955121b226d8ff98aa63586fee7d"
  "git+https://github.com/MiSo1289/more_concepts.git#tag=ea5b6815f5929cdb086f76d43f3e9b122bbcaaeb"
  "git+https://github.com/InCom-0/incerr.git#tag=e58ddf602e1f475e6da86c3795d194c1e47abfdf"

  "git+https://github.com/InCom-0/otfccxx.git#tag=157c2101c95e5ff8b0b735f9c0bc7bc249fda0bb"
  "git+https://github.com/InCom-0/ots_cmake.git#tag=f5ea2ab17c62324e70e4ccb746742780063d67c9"
  "git+https://github.com/InCom-0/incfontdisc.git#tag=d13c483be49fcabb5a7650e32d699ef041b6092c"

  "git+https://github.com/InCom-0/libarchive_superbuild.git#tag=97a5dd7312f03f6d5b1d3877e1de02b8cd112a72"
  "git+https://github.com/rbock/sqlpp23.git#tag=98924536db64b7bfc3a138f6ecf9bd47f60c81da"
)
sha512sums=('f001261e30f3db4cec300d7badffe083a763e8c5ed9574a0cefa1cccf32dd365926125a5909d264cf7ed3a3d229e4679865b83be94e48b3193823c5af1a8cf05'
            '668f0930ca6708577df1dcbf8d3c67159574697a265e5f1b7b4f31101ee8283c95711177c1fed6e96b5af70a13bcf3aeb9065eb4c21de1b5e7f439f3fe2030dc'
            '6a87a01c191d738149d18ac3230d85fbcaf682693b796b6131150487c97be80437666a5f6a77d2506fa07a2dd9e05305b7ca65bb5e926a3639885ef6b1d6deee'
            '6357132ee4eafbd34715008c05ed76f25166b114cf34688188294519c3eafb6075ab10682c89dc8ad4cc6d3d4d7a329f5c20463eee1eab8ef26c9e4b4f01ec20'
            '858578d7163f47d13cb4c015a584b670b6cfaee0b3522278f4d8b7b88d893a924628f61ea2e0964fc3f1314e980c8ef27ec7f890751df4b413393bbfa05e5189'
            'f79417b19036bfa59a55e2d27e4f6845ef240310d2bdd4b66da0903d53100dfcacd722ca2ba0c42e51479b493300c7f0920cf4f9a7512b1a43fdac5a4b3c07e6'
            'fbb001927e6807521b191d3be9ef2c90b3d6261e4b1e041b102715dea7b6d3bd29cb9ae3abf6b9319b0faa3fb425cf7edb4d1c9903723287c5700dbb520a5813'
            '45491f4fef8bcb97bfca4bb6611051546952df7cdb6c4163daeaf52078a3f60e16644e75598d1845bf87af39ca91d620519f336cad0bdacf42c6c645f100ec5f'
            '50caa7d55c44ce94c3518a5184d58ebbfa7d6ce798aa2db3187855e742f46419c2d9b07da89f3ed80022527c5814b0f153c4054dce420c25d06cc99ae989ff17'
            'cc82e2965896f0b6ffb7d0acdcfc7c1382648a8318a11f3eab3314e9c4c964508af09edcb22bfcdd38c633531b5b272d67bd455482e7128c431fee63a469340e'
)

build() {
  local cmake_options=(
    --preset gcc_Release
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    -D CPM_LOCAL_PACKAGES_ONLY=ON
    -D CPM_incplot-lib_SOURCE="$srcdir/incplot-lib"
    -D CPM_incstd_SOURCE="$srcdir/incstd"
    -D CPM_more_concepts_SOURCE="$srcdir/more_concepts"
    -D CPM_incerr_SOURCE="$srcdir/incerr"
    -D CPM_otfccxx_SOURCE="$srcdir/otfccxx"
    -D CPM_ots_SOURCE="$srcdir/ots_cmake"
    -D CPM_incfontdisc_SOURCE="$srcdir/incfontdisc"
    -D CPM_libarchive_superbuild_SOURCE="$srcdir/libarchive_superbuild"
    -D CPM_sqlpp23_SOURCE="$srcdir/sqlpp23"
    -W no-dev
  )

  cd ${pkgname}
  cmake "${cmake_options[@]}"
  cmake --build build
}

check() {
  cd ${pkgname}
  ./build/stage/bin/incplot --version
}

package() {
  cd ${pkgname}
  DESTDIR="$pkgdir" cmake --install build
}