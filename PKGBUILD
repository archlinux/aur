# Maintainer: William Canin <hello.williamcanin@gmail.com>

pkgname=smog-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Turn data into unreadable noise."
arch=('x86_64')
url="https://github.com/orbitbits/smog"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
optdepends=(
  'libxkbcommon: window mode (SMOG_USE_GUI=1)'
  'wayland: window mode on Wayland'
  'libx11: window mode on X11'
  'libxcursor: window mode on X11'
  'libxi: window mode on X11'
  'libxkbcommon-x11: window mode on X11'
)
install='smog.install'
options=('!strip' '!debug')

# - Build and install via makepkg -
# Before building, import the maintainer's GPG key:
#   gpg --keyserver keyserver.ubuntu.com --recv-keys DE28149E82A46E5182C42E716FC4906130203368
# Or via direct file:
#   curl https://raw.githubusercontent.com/orbitbits/pubkey/main/pubkey.asc | gpg --import

validpgpkeys=('DE28149E82A46E5182C42E716FC4906130203368')

source=(
  "smog-$pkgver-linux-x86_64::https://github.com/orbitbits/smog/releases/download/v$pkgver/smog-$pkgver-linux-x86_64"
  "SHA256SUMS::https://github.com/orbitbits/smog/releases/download/v$pkgver/SHA256SUMS"
  "SHA256SUMS.sig::https://github.com/orbitbits/smog/releases/download/v$pkgver/SHA256SUMS.sig"
  "smog-$pkgver.1::https://raw.githubusercontent.com/orbitbits/smog/v$pkgver/docs/man/dist/smog.1"
)

sha256sums=(
  'SKIP'         # binary — verified via GPG
  'SKIP'         # SHA256SUMS — verified via GPG (SHA256SUMS.sig)
  'SKIP'         # GPG signature
  '2c928a69a6188b24da14b0e855c2b11958b2d35c09cb4ebc94a9c9ab576cdf4b' # man page, calculated by main.sh
)

prepare() {
  cd "$srcdir"

  echo "==> Verifying binary via SHA256SUMS..."
  grep "smog-$pkgver-linux-x86_64" SHA256SUMS | sha256sum -c
}

package() {
  install -Dm755 "$srcdir/smog-$pkgver-linux-x86_64" \
    "$pkgdir/usr/bin/smog"

  install -Dm644 "$srcdir/smog-$pkgver.1" \
    "$pkgdir/usr/share/man/man1/smog.1"

  "$pkgdir/usr/bin/smog" --completions bash |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/smog"
  "$pkgdir/usr/bin/smog" --completions zsh |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_smog"
  "$pkgdir/usr/bin/smog" --completions fish |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/smog.fish"
}