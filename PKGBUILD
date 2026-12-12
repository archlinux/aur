# Maintainer: Alexey Manukhin <axxapy@gmail.com>

# Systemd service source:
# https://github.com/virtualhere/script/blob/main/install_server

pkgname=virtualhere-server-bin
pkgver=4.8.9
pkgrel=1
pkgdesc="VirtualHere USB Server for Linux Desktop"
options=('!strip' '!debug')
arch=("i686" "x86_64")
url="https://www.virtualhere.com/usb_server_software"
license=("custom")
provides=("virtualhere")
conflicts=("virtualhere")
backup=('etc/virtualhere/config.ini')
source=('virtualhere.service' 'config.ini')
source_i686=("https://www.virtualhere.com/sites/default/files/usbserver/vhusbdi386")
source_x86_64=("https://www.virtualhere.com/sites/default/files/usbserver/vhusbdx86_64")
sha256sums=('640e6b65a25258a97438c3b4e7d45782b9ffb60b99487fcaeb07a10319d7d51a'
            'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
# Upstream replaces these files in place. Detect the downloaded version in pkgver().
sha256sums_i686=('SKIP')
sha256sums_x86_64=('SKIP')

prepare() {
    # Copy the selected binary rather than changing permissions on the source cache.
    install -m755 "vhusbd${CARCH/i686/i386}" vhusbd
}

pkgver() {
    local help
    help=$("$srcdir/vhusbd" --help 2>/dev/null) || :
    if [[ ${help%%$'\n'*} =~ ([0-9]+\.[0-9]+\.[0-9]+) ]]; then
        printf '%s\n' "${BASH_REMATCH[1]}"
    else
        printf 'Cannot determine VirtualHere server version\n' >&2
        return 1
    fi
}

build() {
    ./vhusbd -l > LICENSE
}

package() {
    install -Dm755 vhusbd              "${pkgdir}/usr/bin/vhusbd"
    install -Dm644 config.ini          "${pkgdir}/etc/virtualhere/config.ini"
    install -Dm644 virtualhere.service "${pkgdir}/etc/systemd/system/virtualhere.service"
    install -Dm644 LICENSE             "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
