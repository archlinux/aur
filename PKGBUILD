# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_author=backslash-app
_basename=backslash
pkgname=${_basename}-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="A fast, extensible launcher for Linux"

license=('MIT')
arch=('x86_64' 'aarch64')
url="https://github.com/backslash-app/backslash"

conflicts=("${_basename}")
provides=("${_basename}")

makedepends=('tar')
depends=('electron' 'nodejs' 'python' 'glibc' 'libgcc' 'gtk4' 'glib2' 'git' 'python' 'gdk-pixbuf2' 'pango' 'graphene' 'hicolor-icon-theme')
optdepends=('bubblewrap: Sandbox for non-TypeScript extensions'
            'gtk4-layer-shell: Overlay on wlroots compositors'
            'wl-clipboard: Clipboard history on Wayland'
            'libsecret: Keyring for extension secrets'
            'wmctrl: Window switcher on X11'
            'fd: Faster file search')

options=('!strip' '!debug')

source_x86_64=("https://github.com/${_author}/${_basename}/releases/download/v${pkgver}/${_basename}_${pkgver}_amd64.deb")
source_aarch64=("https://github.com/${_author}/${_basename}/releases/download/v${pkgver}/${_basename}_${pkgver}_arm64.deb")
sha256sums_x86_64=('41ef686ee0232f2d35be0a61cf8bcda41b8c152591ab9587590d4fd04669ad0f')
sha256sums_aarch64=('efa91981b279aef31c779353ffc2264edda185670ca3df4e7402af9f26e843aa')

package() {
    cd "${pkgdir}"

    # this extracts all into the pkgdir
    tar xf "${srcdir}/data.tar.gz"

    # licence
    mv "${pkgdir}/usr/share/licenses/${_basename}" "${pkgdir}/usr/share/licenses/${pkgname}"
} 
