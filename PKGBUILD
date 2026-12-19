# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: prime-intellect ai-agents coding-agent rlm

pkgname=prime-agent-bin
_pkgname=prime-agent
pkgver=0.10.10
pkgrel=1
pkgdesc='Self-improving RLM agent for coding workflows and long-running autonomous tasks'
arch=('x86_64' 'aarch64')
url='https://github.com/PrimeIntellect-ai/prime-agent'
license=('MIT')
# uv builds the per-user Python kernel (~/.prime/agent/kernel-venv) on first run.
depends=('gcc-libs' 'glibc' 'uv')
optdepends=('git: repository workflows')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_rel="$url/releases/download/v$pkgver"
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_rel/$_pkgname-$pkgver-linux-x64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_rel/$_pkgname-$pkgver-linux-arm64.tar.gz")
# The archive has no top-level directory; it is unpacked straight into the payload dir.
noextract=("$_pkgname-$pkgver-x86_64.tar.gz" "$_pkgname-$pkgver-aarch64.tar.gz")
sha256sums_x86_64=('e9296ca88b4a452d2557b43121d9ef13854ea879cf64cb4bd2a92adc73c2a8e2')
sha256sums_aarch64=('b4e87d833e01f18b890d3d49a8f5a1ba2b69a3ddd5b1591b19b9873a60f85527')

package() {
    # The binary looks for prime-agent-runtime/, skills/ and its assets next to itself
    # (resolved through the /usr/bin symlink). Its self-updater refuses to run outside
    # upstream's managed install directory, so pacman stays in charge of updates.
    local _lib="$pkgdir/usr/lib/$_pkgname"
    install -d "$_lib" "$pkgdir/usr/bin"
    bsdtar -xf "$_pkgname-$pkgver-$CARCH.tar.gz" -C "$_lib" --no-same-owner
    ln -s "/usr/lib/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        "$_lib/LICENSE" "$_lib/PHOTON-LICENSE.md" "$_lib/THIRD-PARTY-NOTICES.txt"
}
