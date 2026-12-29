# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=nymphalis
pkgver=0.1.0
pkgrel=1
pkgdesc='Command-line download manager for gelbooru, desu.uno, mangadex, patreon, and kodik'
arch=('x86_64' 'aarch64')
url='https://github.com/BlucherSKK/nymphalis'
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'cmake')
optdepends=(
  'sqlite: read browser session cookies for desu.uno and patreon.com'
  'ffmpeg: remux and tag audio tracks for kodik downloads'
  'xdg-utils: open browser automatically during login'
)
provides=('nymphalis')
conflicts=('nymphalis-bin')
options=('!lto')
_tag='0.1.0'
_srcdir='nymphalis-0.1.0'
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/BlucherSKK/nymphalis/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('eac649fcbb54c7360cf3d87dcad2f716e80b0a22ecc5b8822c2e2bc5d67504b4')

prepare() {
  cd "${srcdir}/${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple 2>/dev/null || rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export NYMPHALIS_VERSION="${pkgver}"
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "${srcdir}/${_srcdir}"
  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  DESTDIR="${pkgdir}" "${pkgdir}/usr/bin/${pkgname}" add-shell-completions
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
