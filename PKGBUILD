# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: aws bedrock bedrock-agentcore ai-agents

pkgname=agentcore-cli-bin
_pkgname=agentcore-cli
pkgver=1.5.0
pkgrel=1
pkgdesc='Create, develop and deploy agents to Amazon Bedrock AgentCore from the terminal'
arch=('x86_64' 'aarch64')
url='https://github.com/aws/agentcore-cli'
license=('Apache-2.0')
depends=('glibc')
provides=("$_pkgname" 'agentcore')
conflicts=("$_pkgname" 'agentcore')
# Self-contained JavaScript runtime with the app appended: stripping removes the app.
options=('!strip' '!debug')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/aws/agentcore-cli/v$pkgver/LICENSE")
source_x86_64=("agentcore-$pkgver-x86_64::$url/releases/download/v$pkgver/agentcore-linux-x64")
source_aarch64=("agentcore-$pkgver-aarch64::$url/releases/download/v$pkgver/agentcore-linux-arm64")
sha256sums=('09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b')
sha256sums_x86_64=('06a21aa2748113951d0f836b9dec2eb19a117d48ca1085faeec41966cee03550')
sha256sums_aarch64=('51ffe0be21aebb6db436d86062de3d7a79e9854c8339c8e707706161d8354638')

package() {
    install -Dm755 "agentcore-$pkgver-$CARCH" "$pkgdir/usr/bin/agentcore"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
