# Maintainer: Huy Cuong Nguyen <huycn@users.noreply.github.com>

pkgname=s3-file-manager-bin
_name=s3-file-manager
pkgver=1.0.0
pkgrel=1
pkgdesc='Dual-panel file manager for Amazon S3 and S3-compatible storage (Qt 6, prebuilt)'
arch=('x86_64')
url='https://github.com/huycn/s3-file-manager'
license=('MIT')
depends=('curl' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'openssl' 'qrencode'
         'qt6-base' 'qt6-svg' 'qtkeychain-qt6' 'zlib')
optdepends=('qt6-wayland: native Wayland support'
            'aws-cli-v2: aws sso login for AWS SSO profiles')
provides=("$_name")
conflicts=("$_name")
options=('!strip' '!debug')
# Built by the project's release workflow on Arch (packaging/arch/build-prebuilt.sh),
# with the AWS SDK linked statically.
source=("$url/releases/download/v$pkgver/$_name-$pkgver-arch-$CARCH.tar.zst")
sha256sums=('0284c37c7b2aa67c6d32f558095e3e578f7699bb6270836a65e0835d6c113ae2')

package() {
  cp -dr --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_name" "$pkgdir/usr/share/licenses/$pkgname"
}
