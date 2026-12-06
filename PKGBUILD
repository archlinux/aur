# Maintainer: tee < teeaur at duck dot com >

pkgname=rustunnel-bin
pkgver=0.8.10
pkgrel=1
pkgdesc='Self-hosted, secure tunnel server in Rust'
arch=(x86_64)
url='https://rustunnel.com'
license=(AGPL-3.0-or-later)
depends=(glibc libgcc)
provides=(rustunnel)
conflicts=(rustunnel)
_src='https://github.com/joaoh82/rustunnel'
source_x86_64=("$_src/releases/download/v$pkgver/rustunnel-v$pkgver-$arch-unknown-linux-gnu.tar.gz"
  "rustunnel-server-$pkgver::$_src/releases/download/v$pkgver/rustunnel-server-linux-$arch")
source=("$_src/releases/download/v$pkgver/rustunnel-v$pkgver-$arch-unknown-linux-gnu.tar.gz.sha256"
  "rustunnel-server-$pkgver.sha256::$_src/releases/download/v$pkgver/rustunnel-server-linux-$arch.sha256"
  "$_src/raw/v$pkgver/LICENSE"
  "$_src/raw/v$pkgver/deploy/server.toml"
  "$_src/raw/v$pkgver/deploy/rustunnel.service")
b2sums=('7388ba8d0f6dedb79cdf9e08aec831a36903f88b04592be4bb02979f267d907b01f9f678ae1acc7cb1cb202f50a51f0dc70be2ed36ed8cd498fd60b89962f52d'
        'bcb662892042a6405cc62fc7aaf9446bf9115356600fbaadc52e69c8640e2edf56d44f4e5145000cf70c5387d6251ac76cb7afa4716c8e31a60c1e9f872bb933'
        '6e6a9da9488406d5780cbf0952fde9f58dca76c394587b33b6d5eaa390c918b18b1aade7482bf4eb40f26235d56d509c81fe8a373819df5cedd001c338508ae0'
        'fcf6d5b9516ae6d66963f40d4758e7881c6390cebff276310f065db654cc070d7bff2aec214ee2e261703441e006dfa73cd79495e6db89c2c16e4227a829f7ac'
        '9b633d7fec46f2356de4c5d8d0f46cea983ea55fc8f6bbb3b106625d50db6bd8d264a821673e1114b07770b3ac07bdcae9d5a3f04d8e968795d3cab2f6eb33f0')
b2sums_x86_64=('817a2c7146400a4a01db39d8054cc2b659379e708df9356e91bc0f57ea22af04cd6ca26e95ff70da39961809c44414b7f7e1ddeb1bde6735bf2b87e64e8d9c71'
               '0923bb83d499d3a1dba2099404349fd94e65bdc16251d5b8b19e204b2500530a56896e8e3552ad460fbc8f18f14f9001e508adab4034b7d8aaa084b388dcf194')

package() {
  sed -i "s|/local||" rustunnel.service
  install -Dm644 server.toml -t "$pkgdir/etc/rustunnel/"
  install -Dm644 rustunnel.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm755 rustunnel rustunnel-mcp -t "$pkgdir/usr/bin/"
  install -Dm755 rustunnel-server-$pkgver "$pkgdir/usr/bin/rustunnel-server"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
