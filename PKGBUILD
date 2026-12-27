# Maintainer: Nikita Kolmogorov <ubuntu@borodutch.com>
# Made from linux/packaging/aur-cli/PKGBUILD in https://github.com/backmeupplz/plaintext: for each release its release
# workflow fills in the version and the sums from the release's SHA256SUMS, signed by the release key, and pushes it here.
pkgname=plaintext-bin
pkgver=0.1.24
pkgrel=1
pkgdesc='Post-quantum, end-to-end encrypted password manager: command line and MCP server'
arch=('x86_64' 'aarch64')
url='https://getplaintext.org'
license=('MIT')
optdepends=('gnome-keyring: keeps the Secret Key and the session in a Secret Service (or PLAINTEXT_KEYCHAIN=file)'
            'kwallet: keeps the Secret Key and the session in a Secret Service on KDE'
            'libfido2: udev rules for security keys on setups without a logged-in seat')
provides=('plaintext')
conflicts=('plaintext')
options=('!debug' '!strip') # the release's static binaries, built and stripped already
_release=https://github.com/backmeupplz/plaintext/releases/download/v$pkgver
# pkgrel in the local names, so a rebuild (next pkgrel) never meets an AUR helper's cached copy of the old tarball
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/backmeupplz/plaintext/v$pkgver/LICENSE")
source_x86_64=("plaintext-$pkgver-$pkgrel-x86_64.tar.gz::$_release/plaintext-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("plaintext-$pkgver-$pkgrel-aarch64.tar.gz::$_release/plaintext-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('2c25f03189db7cff9d30559cef7c46f381e4287c0cf868f1cb1c191fa7cddc97')
sha256sums_x86_64=('8c67d937458ae1563f222979a375af01ff8b3497b2e588fd7bc2b1067f54649b')
sha256sums_aarch64=('4c7d315a1cf5d6cd300b0aa2c42dbf4f2dd2e281b717d428c9772cf13e404217')

package() {
  install -Dm755 plaintext "$pkgdir/usr/bin/plaintext"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
