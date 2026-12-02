# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=orbit-music
pkgver=0.3.7
pkgrel=1
_srcdir="orbit-${pkgver}"
pkgdesc="Terminal music player with cover art and yt-dlp downloads"
arch=('x86_64' 'aarch64')
url="https://github.com/sihooleebd/orbit"
license=('MIT')
depends=('glibc' 'libgcc' 'alsa-lib' 'dbus')
makedepends=('cargo' 'pkgconf')
optdepends=('yt-dlp: download tracks'
            'ffmpeg: play more audio formats')
conflicts=('orbit' 'orbit-bin' 'orbit-tui-bin')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('3101d559c43cfe45c10f88aaa41436edbfd6a6d16953994599d8fc8aced4b07b')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "${_srcdir}"
  install -Dm755 "target/release/orbit" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
