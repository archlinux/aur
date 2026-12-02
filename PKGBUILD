# Maintainer: Phil Kulak <phil@kulak.us>
pkgname=matui
pkgver=2.1.0
pkgrel=1
pkgdesc="An opinionated Matrix TUI client."
makedepends=('cargo')
checkdepends=('ffmpeg')
optdepends=('ffmpeg: thumbnails for uploaded videos and animated images')
arch=('x86_64')
url="https://github.com/pkulak/matui"
license=('GPL2')
source=("$pkgname-$pkgver.tar.gz::https://github.com/pkulak/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('483655695578832566cdc1975e91c22b1857dd8135729adf2bbf9bb60b72013ba588731d083636d4fd341e24df98a9434458f7d6bcf262ef0c688d9aacee9716')

build() {
    cd "$pkgname-$pkgver"
    env -u CFLAGS -u CXXFLAGS -u LDFLAGS cargo build --release --locked --all-features
}

check() {
    cd "$pkgname-$pkgver"
    env -u CFLAGS -u CXXFLAGS -u LDFLAGS cargo test --release --locked
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm 755 target/release/${pkgname} -t "${pkgdir}/usr/bin"
}

