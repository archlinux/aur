# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=senpi
pkgver=2026.12.18_10
pkgrel=1
_npmver=${pkgver//_/-}
# Source commit recorded in the npm provenance attestation.
_commit=cc1bf3837c72a13b6a1fd10a09d49d79158e8b42
pkgdesc='Opinionated coding agent CLI based on pi'
arch=('x86_64' 'aarch64')
url='https://github.com/code-yeongyu/senpi'
license=('MIT')
depends=('nodejs>=24' 'glibc' 'gcc-libs' 'libxcb' 'ripgrep')
makedepends=('npm')
optdepends=(
  'git: repository-aware workflows and package installation'
  'fd: faster file discovery'
  'python: Python eval kernel support'
)
conflicts=('senpi-bin' 'senpi-git')
options=('!strip' '!debug')

source=(
  "$pkgname-$_npmver.tgz::https://registry.npmjs.org/@code-yeongyu/senpi/-/senpi-$_npmver.tgz"
  "$pkgname-$_npmver-LICENSE::https://raw.githubusercontent.com/code-yeongyu/senpi/$_commit/LICENSE"
)
noextract=("$pkgname-$_npmver.tgz")
sha256sums=('ff6a9c456279907d35883fc769d34e0b047cae32e71815257e1f6a37e1382527'
            'b572487f123bf259487f7dab25923af16fecd08ed7a2c50964f393282dba883c')

build() {
  # Resolve dependencies before fakeroot; npm can stall in its interposed I/O.
  rm -rf "$srcdir/npm-stage"
  npm install -g \
    --ignore-scripts \
    --prefix "$srcdir/npm-stage" \
    --cache "$srcdir/npm-cache" \
    --no-audit --no-fund --loglevel=warn \
    "$srcdir/$pkgname-$_npmver.tgz"
}

package() {
  local _target="$pkgdir/usr/lib/node_modules/@code-yeongyu/$pkgname"
  local _native_arch=x64

  if [[ $CARCH == aarch64 ]]; then
    _native_arch=arm64
  fi

  install -d "$pkgdir/usr"
  cp -a "$srcdir/npm-stage/." "$pkgdir/usr/"
  rm -f "$pkgdir/usr/bin/pi"
  rm -rf "$pkgdir/usr/etc"
  # Keep only native helpers matching this Linux architecture.
  local _tui_native="$_target/node_modules/@earendil-works/pi-tui/native"
  local _pty_prebuilds="$_target/node_modules/@earendil-works/pi-pty/native/prebuilds"
  local _grep_prebuilds="$_target/native/prebuilds"
  local _native_dir

  for _native_dir in "$_tui_native"/*; do
    [[ -d $_native_dir ]] || continue
    [[ ${_native_dir##*/} == linux ]] || rm -rf "$_native_dir"
  done
  for _native_dir in "$_tui_native/linux/prebuilds"/*; do
    [[ -d $_native_dir ]] || continue
    [[ ${_native_dir##*/} == linux-$_native_arch ]] || rm -rf "$_native_dir"
  done
  for _native_dir in "$_pty_prebuilds"/* "$_grep_prebuilds"/*; do
    [[ -d $_native_dir ]] || continue
    [[ ${_native_dir##*/} == linux-$_native_arch ]] || rm -rf "$_native_dir"
  done
  rmdir --ignore-fail-on-non-empty "$_tui_native" "$_pty_prebuilds" 2>/dev/null || true
  rm -rf "$_target/node_modules/marked/man"
  chmod -R go-w "$pkgdir/usr"
  find "$pkgdir/usr" -type d -exec chmod 755 {} +
  chown -R root:root "$pkgdir"

  install -Dm644 "$srcdir/$pkgname-$_npmver-LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
