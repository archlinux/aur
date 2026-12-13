pkgname=oh-my-pi-git
pkgver=19.6.0.r11.g18eece4
pkgrel=1
pkgdesc="AI Coding agent for the terminal — hash-anchored edits, optimized tool harness, LSP, Python, browser, subagents, and more (git build)"
arch=('x86_64' 'aarch64')
url="https://github.com/can1357/oh-my-pi"
license=('MIT')
provides=('oh-my-pi' 'omp')
conflicts=('oh-my-pi')
depends=('glibc' 'gcc-libs')
makedepends=('git' 'rustup' 'cmake' 'make' 'bun')
optdepends=('bun: JS debugging and eval kernel')
# !strip: stripping corrupts the payload `bun build --compile` stores in the executable.
options=('!lto' '!strip' '!debug')

source=("git+https://github.com/can1357/oh-my-pi.git")
sha256sums=('SKIP')

pkgver() {
  cd "oh-my-pi"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "oh-my-pi"
  git submodule update --init --recursive
  bun install --frozen-lockfile
}

build() {
  cd "oh-my-pi"
  # `ci` profile: thin LTO, no debuginfo, symbols stripped (default `local` keeps everything).
  # The toolchain comes from rust-toolchain.toml; rustup installs it on first use.
  export OMP_NATIVE_CARGO_PROFILE=ci
  bun run build:native
  cd packages/coding-agent
  bun run build
}

package() {
  cd "oh-my-pi"
  install -Dm755 packages/coding-agent/dist/omp "$pkgdir/usr/bin/omp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
