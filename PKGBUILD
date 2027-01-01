# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# Prebuilt helper for Meridian. The binary package is built by CI from the
# meridian-picture-loader sources (crates.io) and hosted on GitHub releases,
# so installing this package never compiles anything on the user's machine.

pkgname=meridian-picture-loader-bin
pkgver=0.12.1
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
sha256sums=('98ac6da2df43075cfacd97d6f935385a301ddd4d8911bb0caf9d4a3759142935')

package() {
  # The artifact is already a complete Arch package; unpack its payload as-is.
  bsdtar -xf "meridian-picture-loader-$pkgver-1-x86_64.pkg.tar.zst" -C "$pkgdir" usr
}
