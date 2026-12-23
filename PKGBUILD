# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=ledfx
pkgver=2.2.1
pkgrel=1
pkgdesc="Network based LED effect controller"
arch=(any)
url="https://github.com/LedFx/LedFx"
license=(GPL-3.0-only)
depends=(
    'python'
    'python-numpy'
    'python-cffi'
    'python-aiohttp'
    # LedFx 2.2.x only works with the aiosendspin 9.1 client API
    'python-aiosendspin>=9.1.1'
    'python-aiosendspin<9.2.0'
    'python-aubio-ledfx'
    'python-certifi'
    'python-multidict'
    'python-openrgb'
    'python-paho-mqtt'
    'python-psutil'
    'python-pyserial'
    'python-pystray'
    'python-rtmidi'
    'python-requests'
    'python-sacn'
    'python-sentry_sdk'
    'python-sounddevice'
    'python-icmplib'
    'python-voluptuous'
    'python-zeroconf'
    'python-pillow'
    'python-flux-led'
    'python-lifx-async'
    'python-osc'
    'python-pybase64'
    'python-mss'
    'python-stupidartnet'
    'python-dotenv'
    'python-pyfastnoiselite-ledfx'
    'python-netifaces2'
    'python-packaging'
    'python-xled'
    'python-samplerate-ledfx'
    'python-audio-hotplug'
    'python-uvloop'
    'python-dbus-fast'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-pdm-backend')
optdepends=(
    'python-pyflac: FLAC audio from Sendspin servers'
    'python-rpi-ws281x: WS281x LED strips on a Raspberry Pi'
)
source=("https://github.com/LedFx/LedFx/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('12f8da60173d1051b33f6cafbb9ab1e7e6deb90cda97f22d6eb0ff665e3cfaba')

build() {
    cd "LedFx-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "LedFx-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl

    cat > "$pkgdir/usr/bin/ledfx" << 'EOF'
#!/bin/bash
IS_RELEASE=true exec -a ledfx python3 -m ledfx "$@"
EOF
}
