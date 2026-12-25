# Maintainer:
# Contributor: KokaKiwi <kokakiwi+aur@kokakiwi.net>

## options
: ${_use_sodeps:=false}
: ${_exclude_tests=}

_pkgname="dwarfs"
pkgname="$_pkgname-git"
pkgver=0.15.10.r1188.g30ca02c
pkgrel=1
pkgdesc="A fast high compression read-only file system"
url="https://github.com/mhx/dwarfs"
license=(
  'MIT'          # read
  'GPL-3.0-only' # write, tests
)
arch=('x86_64')

depends=(
  'boost-libs'
  'brotli'
  'double-conversion'
  'flac'
  'fmt'
  'fuse3'
  'gflags'
  'google-glog'
  'libarchive'
  'lz4'
  'openssl'
  'xxhash'
  'xz'
  'zstd'
)
makedepends=(
  'cmake'
  'git'
  'ninja'

  'boost'
  'nlohmann-json'
  'python'
  'python-markdown-it-py'
  'python-mistletoe' # render manpage
  'range-v3'
  'ruby-ronn-ng'
  'utf8cpp'
)
checkdepends=(
  'gtest'
)

_pkgsrc="$_pkgname"
source=("$_pkgsrc"::"git+$url.git")
sha256sums=('SKIP')

pkgver() (
  cd "$_pkgsrc"
  local _tmp _tag _version _revision _commit
  _tmp=$(git tag | grep -Ev '[A-Za-z][A-Za-z]' | sed -E 's&([^0-9]*)(\S+)$&\2 \1\2&' | sort -rV | head -1)
  _version=$(cut -f1 -d' ' <<< ${_tmp:?})
  _tag=$(cut -f2 -d' ' <<< ${_tmp:?})
  _revision=$(git rev-list --count --cherry-pick "$_tag"...HEAD)
  _commit=$(git rev-parse --short=7 HEAD)
  printf '%s.r%s.g%s' "${_version:?}" "${_revision:?}" "${_commit:?}"
)

prepare() {
  cd "$_pkgsrc"
  git submodule update --init --recursive --depth=1
}

build() {
  local _cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX='/usr'
    -DCMAKE_INSTALL_SBINDIR='bin'
    -Wno-author

    -DPREFER_SYSTEM_GTEST=ON
    -DWITH_TESTS=$CHECKFUNC
  )

  cmake "${_cmake_options[@]}"
  cmake --build build
}

check() {
  local _jobs=$(grep -Pom1 -- '-j\K[0-9]+' <<< "$MAKEFLAGS")
  local _test_opts=(
    --test-dir build
    --output-on-failure
    --parallel ${_jobs:-}
    --verbose
    -E "${_exclude_tests}"
  )
  ctest "${_test_opts[@]}"
}

package() {
  if [[ "${_use_sodeps::1}" == "t" ]]; then
    eval "depends+=(
      'libbrotlidec.so'
      'libbrotlienc.so'
      'libFLAC++.so'
      'libFLAC.so'
      'libboost_chrono.so'
      'libboost_filesystem.so'
      'libboost_process.so'
      'libboost_program_options.so'
      'libfmt.so'
    )"
  fi

  DESTDIR="$pkgdir" cmake --install build

  # fix symlink
  ln -sf dwarfs "$pkgdir/usr/bin/mount.dwarfs"

  # license
  install -Dm644 "$_pkgsrc"/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
