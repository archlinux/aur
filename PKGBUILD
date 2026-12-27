# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Prebuilt helper for Meridian. The binary package is built by CI from the
# meridian-picture-loader sources (crates.io) and hosted on GitHub releases,
# so installing this package never compiles anything on the user's machine.

pkgname=meridian-picture-loader-bin
pkgver=0.9.0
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
sha256sums=('b511f3e9b3b91d62270f20ee54c13be57578b1c941f400256939464027f872bc')

package() {
  # The artifact is already a complete Arch package; unpack its payload as-is.
  bsdtar -xf "meridian-picture-loader-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
