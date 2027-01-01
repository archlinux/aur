# Maintainer: KOWX712 <leecc0503@gmail.com>
pkgname=dexsql-bin
pkgver=0.2.0
pkgrel=2
pkgdesc="SQL for Android apk and dex files"
arch=('x86_64' 'aarch64')
url="https://dexsql.lsposed.org"
license=('custom')
depends=('glibc')
source=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.0/LICENSE"
        "https://github.com/LSPosed/dexsql-release/releases/download/v0.2.0/LICENSE-AUXILIARY")
source_x86_64=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.0/dexsql-linux-amd64")
source_aarch64=("https://github.com/LSPosed/dexsql-release/releases/download/v0.2.0/dexsql-linux-arm64")
sha256sums=('c102f9c263bd104b5bc0b222e620b260404f049091c99f99bad67728ad500e3e'
            '5627c726fd5c7eb7f66db7720c4300ccc618e0dbad8b2ad466dd52b27329bb8a')
sha256sums_x86_64=('5abc4b95b1c170428d36c55370796da6274faa8f9229d26da769e5842a83e2df')
sha256sums_aarch64=('f3819b30b10c866e250fe22381552480562cb0b1cd73293bb1fb39039718534b')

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
