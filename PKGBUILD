# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=bitwarden-cli-bin
pkgver=2026.11.2
pkgrel=1
pkgdesc="The command line vault"
arch=('x86_64' 'aarch64')
url="https://bitwarden.com"
license=('GPL-3.0-only AND LicenseRef-Bitwarden-License-v1.0')
depends=(
  'libgcc'
  'libstdc++'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip')
source=("LICENSE_BITWARDEN-$pkgver.txt::https://raw.githubusercontent.com/bitwarden/clients/refs/tags/cli-v$pkgver/LICENSE_BITWARDEN.txt")
source_x86_64=("https://github.com/bitwarden/clients/releases/download/cli-v$pkgver/bw-bit-linux-$pkgver.zip")
source_aarch64=("https://github.com/bitwarden/clients/releases/download/cli-v$pkgver/bw-bit-linux-arm64-$pkgver.zip")
sha256sums=('955ba776275f22852e50034ca83acff1e9fffea58e7ffde9f5d1b0c6f0bce79a')
sha256sums_x86_64=('977bd4e52e0164285cd0567fc1767d5ce768eb325ca3cf6fde07ae0782f480c1')
sha256sums_aarch64=('194bb99a8c676440568a432d7411268e4cab5f8eed5a72facf21645f6f2e8730')

build() {

  # Generate completions
  ./bw completion --shell zsh > _bw
}

package() {
  install -Dm755 bw -t "$pkgdir/usr/bin/"
  install -Dm644 _bw -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 LICENSE_BITWARDEN-$pkgver.txt \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE_BITWARDEN.txt"
}
