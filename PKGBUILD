# Maintainer: KOWX712 <leecc0503@gmail.com>
pkgname=dexsql-bin
pkgver=0.2.0
pkgrel=1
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
sha256sums_x86_64=('d3d74d96d5bccdf22f7a5bd6a2b9cf428cdc78f597bc148f1a5e79ed59e5158b')
sha256sums_aarch64=('bd14cdcaae762db40c36eebd5692d45a28a710aa77dff1c1889c881d8748594b')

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
