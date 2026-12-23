# Maintainer: Tobias Brox <t-arch@tobixen.no>
pkgname=inventory-md
pkgver=0.17.0
pkgrel=1
pkgdesc="A flexible markdown-based inventory management system"
url="https://github.com/tobixen/inventory-md"
arch=('any')
license=('GPL-3.0-or-later')
depends=('python' 'python-pillow' 'python-markdown-it-py' 'python-argcomplete')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling' 'python-hatch-vcs')
optdepends=(
    'python-fastapi: API server and chat functionality'
    'python-uvicorn: API server'
    'python-anthropic: Claude AI chat integration'
    'python-pyzbar: Barcode scanning'
    'python-easyocr: OCR text extraction'
    'python-multipart: photo upload in the API server'
    'python-qrcode: label printing'
    'python-reportlab: label printing'
    'python-niquests: category lookups'
    'python-yaml: YAML configuration'
)
backup=('etc/inventory-md/example.conf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/tobixen/inventory-md/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6591661c6d9fea9f05479dfaec7247163dcad94cf29e5ffb1e7c8fcea6405225')

build() {
    cd "${pkgname}-${pkgver}"
    export SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${pkgname}-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl

    # Install systemd service files
    install -Dm644 systemd/inventory-api@.service "$pkgdir/usr/lib/systemd/system/inventory-api@.service"
    install -Dm644 systemd/inventory-web@.service "$pkgdir/usr/lib/systemd/system/inventory-web@.service"

    # Fix ExecStart path for system-wide installation
    sed -i 's|/opt/inventory-md/venv/bin/inventory-md|/usr/bin/inventory-md|g' \
        "$pkgdir/usr/lib/systemd/system/inventory-api@.service" \
        "$pkgdir/usr/lib/systemd/system/inventory-web@.service"

    # Install example configuration
    install -Dm644 /dev/stdin "$pkgdir/etc/inventory-md/example.conf" << 'CONF'
# inventory-md configuration
# Copy this file to /etc/inventory-md/<instance>.conf
# and adjust the values for your instance.

# Path to inventory directory (containing inventory.md/inventory.json)
INVENTORY_PATH=/var/lib/inventory/myinstance

# API server port
API_PORT=8765

# API server host (use 0.0.0.0 to listen on all interfaces)
API_HOST=127.0.0.1

# Web server port (optional, for static file serving)
WEB_PORT=8080

# Anthropic API key for Claude chat (optional)
#ANTHROPIC_API_KEY=sk-ant-...
CONF
}
