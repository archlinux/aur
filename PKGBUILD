# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Prebuilt helper for Meridian. The binary package is built by CI from the
# meridian-picture-loader sources (crates.io) and hosted on GitHub releases,
# so installing this package never compiles anything on the user's machine.

pkgname=meridian-picture-loader-bin
pkgver=0.11.2
pkgrel=1
pkgdesc='Decodes one picture for Meridian, shut off from everything but its input and output (prebuilt)'
arch=('x86_64')
url='https://github.com/zsh-ncursed/meridian-picture-loader'
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('meridian-picture-loader')
conflicts=('meridian-picture-loader')
optdepends=(
  'libde265: H.265/HEVC (HEIC) decoding'
  'dav1d: AV1/AVIF decoding'
)
source=("meridian-picture-loader-$pkgver-1-x86_64.pkg.tar.zst::https://github.com/zsh-ncursed/meridian-picture-loader/releases/download/v$pkgver/meridian-picture-loader-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('b223c038f3e7d7ab62f116f5b74b74b19e1950a1f8aaab3a89777be959ab7c46')

package() {
  # The artifact is already a complete Arch package; unpack its payload as-is.
  bsdtar -xf "meridian-picture-loader-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
