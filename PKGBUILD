# Maintainer: KOWX712 <leecc0503@gmail.com>
pkgname=dexsql-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="SQL for Android apk and dex files"
arch=('x86_64' 'aarch64')
url="https://dexsql.lsposed.org"
license=('custom')
depends=('glibc')
source=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.1/LICENSE"
        "https://github.com/LSPosed/dexsql-release/releases/download/v0.2.1/LICENSE-AUXILIARY")
source_x86_64=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.1/dexsql-linux-amd64")
source_aarch64=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.1/dexsql-linux-arm64")
sha256sums=('c102f9c263bd104b5bc0b222e620b260404f049091c99f99bad67728ad500e3e'
            '5627c726fd5c7eb7f66db7720c4300ccc618e0dbad8b2ad466dd52b27329bb8a')
sha256sums_x86_64=('f037e531e495ada8e071dbd15e6699c34c9b5e58caab05a1a5285189f47d489d')
sha256sums_aarch64=('89acf6fa557ac6c162957589fef9465ecc1198cd122a54ba37cf815b7b997eb6')

package() {
  case "$CARCH" in
    x86_64)  _bin="dexsql-linux-amd64" ;;
    aarch64) _bin="dexsql-linux-arm64" ;;
    *) echo "unsupported arch: $CARCH" >&2; return 1 ;;
  esac
  install -Dm755 "$_bin" "$pkgdir/usr/bin/dexsql"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE-AUXILIARY "$pkgdir/usr/share/licenses/$pkgname/LICENSE-AUXILIARY"
}
