# Maintainer: tee < teeaur at duck dot com >
pkgname=matrixclaw-bin
pkgver=0.2.5
pkgrel=1
pkgdesc="Always-on local AI assistant and AI coding agent runtime in Go"
arch=(x86_64)
url="https://matrixclaw.foresko.com"
license=(MIT)
provides=(matrixclaw)
conflicts=(matrixclaw)
_src="https://github.com/Suren878/matrixclaw"
source_x86_64=("$_src/releases/download/v$pkgver/matrixclaw-v$pkgver-linux-amd64.tar.gz")
b2sums_x86_64=('747c0b82dd146c75ca694a5f875fb4a0c1a811ced8027cc65f780a672c2e80fb831be68e926a257567ce86cbb8d4f245ebf04cb4fb8a5d353dad8d47ead530e8')

package() {
  install -Dm755 matrixclaw matrixclawd matrixclaw-telephony-gateway -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 docs/* README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm755 scripts/install_voice_runtime.sh -t "$pkgdir/usr/share/doc/$pkgname/scripts/"
  install -Dm644 scripts/README.md -t "$pkgdir/usr/share/doc/$pkgname/scripts/"
}
