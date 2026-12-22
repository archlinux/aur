# Maintainer: Jakub Klinkovský <lahwaacz at archlinux dot org>

pkgname=jacamar-ci
pkgver=0.32.0
pkgrel=1
pkgdesc="HPC focused CI/CD driver for the GitLab custom executor"
arch=(x86_64)
url="https://gitlab.com/ecp-ci/jacamar-ci"
license=('Apache-2.0 OR MIT')
depends=(
  bash
  git
  glibc
  libseccomp libseccomp.so=2-64
)
makedepends=(go)
# disable LTO for reproducible cgo links with full RELRO
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz"
        remove-trimpath.patch
        enable-debug-symbols.patch)
b2sums=('71ebd1e2893b405cafab38fef782baa9a37606b7104aa7ebd95fb7b10c7f9a1883595f4d1e012eea35c4b66dfaaf77058e90a6d1dc0eb218f321c817ec58a6c0'
        '155546d3c11326f46a4a6fc620f372fbea787c7e95d44566a3e3758100c931fa586d69ec86400753b2b62abee62b4a51504a2e12c4c912465f81df898185ee34'
        'c5eef61dbb544445949952d8b5f4b9b31f45e805c27fd76c7b2a0e80d02a7465d7b29b0dd7b886c16da4981fb379a58b5cb455c75a76c3e51f58fcbabfd19b0b')

prepare() {
  cd "$pkgname-v$pkgver"
  # remove -trimpath from build targets
  patch -p1 < ../remove-trimpath.patch
  # keep DWARF symbols and disable DWARF compression for debug packages
  patch -p1 < ../enable-debug-symbols.patch
}

build() {
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -mod=vendor -modcacherw -buildvcs=false"
  # debugedit does not support Go's DWARF5 .debug_line format yet
  export GOEXPERIMENT=nodwarf5

  local _builddate
  _builddate="$(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%s)}" +'%Y-%m-%dT%H:%M:%S%z')"

  cd "$pkgname-v$pkgver"
  make VERSION="$pkgver" GITCOMMIT=unknown BUILDDATE="$_builddate" build
}

check() {
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -mod=vendor -modcacherw -buildvcs=false"
  export GOEXPERIMENT=nodwarf5

  cd "$pkgname-v$pkgver"
  local _packages
  mapfile -t _packages < <(go list ./... | grep -v -E "gitlab.com/ecp-ci/jacamar-ci/(cmd|test|tools)")
  # Skip environment-dependent subtests: root's shell is /usr/bin/bash on Arch
  # (upstream expects /bin/bash), and the build user's home directory is not 0700.
  go test -p 1 -tags netgo -timeout 2m \
    -skip 'Test_verifyBasePermissions/home_directory_specified|Test_validateShell/bash' \
    "${_packages[@]}"
}

package() {
  cd "$pkgname-v$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -vDm 644 LICENSE LICENSE-APACHE LICENSE-MIT -t "$pkgdir"/usr/share/licenses/$pkgname/
}
