# Maintainer: isaacangello <isaacangello@inf.ufpell.edu.br>
# Standalone Bun binaries (~100 MB per architecture), published on GitHub Releases.
pkgname=nimsync-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Sync free-first AI provider models (NVIDIA NIM, Google AI Studio, Groq, OpenRouter, AIHubMix, custom) with the OpenCode model whitelist"
arch=('x86_64' 'aarch64')
url="https://github.com/isaacangello/nimsync"
license=('MIT')
depends=('glibc')
options=('!strip') # Keep the embedded payload in Bun-compiled binaries.
provides=('nimsync')
conflicts=('nimsync')
_url="https://github.com/isaacangello/nimsync/releases/download/v${pkgver}"
source=("nimsync-LICENSE-${pkgver}::https://raw.githubusercontent.com/isaacangello/nimsync/v${pkgver}/LICENSE")
sha256sums=('75cdde8fdba948258a170beb8095fac4a0967a04e213d51a58eaafdd78c3f9ac')
source_x86_64=("${_url}/nimsync-${pkgver}-linux-x64")
source_aarch64=("${_url}/nimsync-${pkgver}-linux-arm64")
sha256sums_x86_64=('a23d786326940fa968cebf7f21e7606256195b28501416d6f0074b6655c6f716')
sha256sums_aarch64=('fe88c7a576ccfb955a49925ee6da83de772e5a11db6300a94b2ca015b1645820')

case "${CARCH}" in
  x86_64) _bin="nimsync-${pkgver}-linux-x64" ;;
  aarch64) _bin="nimsync-${pkgver}-linux-arm64" ;;
esac

package() {
  install -Dm755 "${srcdir}/${_bin}" "${pkgdir}/usr/bin/nimsync"
  install -Dm644 "${srcdir}/nimsync-LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
