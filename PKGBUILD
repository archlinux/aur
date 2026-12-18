# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: ai-coding ai-agents agent-workflows claude-code codex

pkgname=archon-cli-bin
_pkgname=archon-cli
pkgver=0.20.1
pkgrel=1
pkgdesc='Harness builder for AI coding: deterministic, repeatable agent workflows (CLI)'
arch=('x86_64' 'aarch64')
url='https://github.com/coleam00/Archon'
license=('MIT')
depends=('glibc')
optdepends=('git: run workflows in git repositories'
            'claude-code: Claude provider'
            'openai-codex: Codex provider')
provides=("$_pkgname")
# archon-appimage is the unrelated Warcraft Logs uploader; it also ships /usr/bin/archon.
conflicts=("$_pkgname" 'archon-appimage')
# Self-contained JavaScript runtime with the app appended: stripping removes the app.
options=('!strip' '!debug')
install=archon-cli-bin.install
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/coleam00/Archon/v$pkgver/LICENSE")
source_x86_64=("archon-$pkgver-x86_64::$url/releases/download/v$pkgver/archon-linux-x64")
source_aarch64=("archon-$pkgver-aarch64::$url/releases/download/v$pkgver/archon-linux-arm64")
sha256sums=('be39e59fb1d5f09c831ab6d8d38cba6d07812afb27eed300520dc493580cc7f6')
sha256sums_x86_64=('53d9255c42e1e95604bfd6b26988aa97deeaeffca778b79a0e0c4b580039d5d4')
sha256sums_aarch64=('69d789300e7b933f5fa9d8b2af909e7c3d2f5e8885c8edf4f70c32f4c4bf55f6')

package() {
    install -Dm755 "archon-$pkgver-$CARCH" "$pkgdir/usr/bin/archon"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
