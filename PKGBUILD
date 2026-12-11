# Maintainer: Simon Désaulniers <sim.desaulniers@gmail.com>

pkgname=comfy-mcp
pkgver=0.11.0
pkgrel=1
pkgdesc="Local MCP server for ComfyUI, wrapping comfy-cli over stdio"
arch=('any')
url="https://github.com/Comfy-Org/comfy-mcp"
license=('AGPL-3.0-or-later')
depends=('python')
optdepends=(
    'comfyui: local ComfyUI installation managed by the comfyui package'
    'comfyui-system: local ComfyUI installation using system Python packages'
    'git: comfy-cli workspace and update commands'
)
install="$pkgname.install"
source=(
    'comfy-mcp.sh'
    'comfy-mcp-setup'
    "$pkgname.install"
    'README.md'
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

package() {
    install -Dm755 "$srcdir/comfy-mcp.sh" "$pkgdir/usr/bin/comfy-mcp"
    install -Dm755 "$srcdir/comfy-mcp-setup" "$pkgdir/usr/bin/comfy-mcp-setup"
    install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
