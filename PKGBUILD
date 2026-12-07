# Maintainer: ooxxcc <chinazp1@gmail.com>
pkgname=alma-server-bin
pkgver=0.4.1782
pkgrel=1
pkgdesc="Headless Alma server: the full Alma agent backend without the desktop window, used from phone, browser or terminal, repackaged from the official Linux release"
arch=('x86_64' 'aarch64')
url="https://alma.now/"
license=('LicenseRef-Proprietary')
# Self-contained bundle (Node.js, native modules, bun, uv, Go server); stripping breaks it
options=('!strip' '!debug')
install="alma-server-bin.install"

source=('alma-server@.service' 'alma-server.service' 'systemd.md')
sha256sums=('52dd8dc31c76d37d994cc0ed76885ed61c7a359dc288c1e86a7ba50b6db92163'
            '8aac1fa4c06ea6a67e6e22a1da07b5e9d240da8ca1a119c56a432535a2ca3661'
            '7c0fba3df908e285ef2062f50d83339ea0d2ec11d235cb9a2875ddf99d4fa89f')

source_x86_64=("alma-server-${pkgver}-linux-x64.tar.gz::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/alma-server-${pkgver}-linux-x64.tar.gz")
source_aarch64=("alma-server-${pkgver}-linux-arm64.tar.gz::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/alma-server-${pkgver}-linux-arm64.tar.gz")

sha256sums_x86_64=('839ab4c56ad1d2bce34a32ae76b2a7130e096a723e61e8ce9643800cc6c342c2')
sha256sums_aarch64=('0dde3a513e05fb9339ed701e978812d9d32cd935caab057630d7a13cbb6ddeb4')

package() {
    local _suffix
    case "$CARCH" in
        x86_64)  _suffix=x64 ;;
        aarch64) _suffix=arm64 ;;
    esac

    # Upstream canonical layout: the whole self-contained tree lives in
    # /opt/alma-server. bin/alma-server is a sh launcher that resolves its own
    # real path (readlink -f), so the /usr/bin symlink follows the bundle.
    install -dm755 "${pkgdir}/opt"
    cp -a "${srcdir}/alma-server-${pkgver}-linux-${_suffix}" "${pkgdir}/opt/alma-server"
    install -d "${pkgdir}/usr/bin"
    ln -s /opt/alma-server/bin/alma-server "${pkgdir}/usr/bin/alma-server"

    install -Dm644 alma-server@.service -t "${pkgdir}/usr/lib/systemd/system"
    install -Dm644 alma-server.service -t "${pkgdir}/usr/lib/systemd/user"
    install -Dm644 systemd.md -t "${pkgdir}/usr/share/doc/alma-server-bin"
}
