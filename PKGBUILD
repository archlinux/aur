# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=onorca-bin
pkgver=1.4.323
pkgrel=2
pkgdesc="Orca - next-gen IDE for working with a fleet of parallel coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/stablyai/orca"
license=('MIT')
# Electron runtime + the AT-SPI/automation stack the deb declares
# (python3, python3-gi, gir1.2-atspi-2.0, xdotool, xclip, xvfb) that Orca uses
# to drive GUIs for its parallel agents. python-gobject + at-spi2-core cover
# python3-gi and the Atspi-2.0 typelib.
depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'dbus'
    'expat'
    'libgcc' 'libstdc++'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libcups'
    'libnotify'
    'libsecret'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'libxss'
    'libxtst'
    'mesa'
    'nspr'
    'nss'
    'pango'
    'python'
    'python-gobject'
    'util-linux-libs'
    'xclip'
    'xdg-utils'
    'xdotool'
    'xorg-server-xvfb'
)
optdepends=('libappindicator-gtk3: system tray indicator support'
            'vulkan-icd-loader: GPU (Vulkan) backend for voice transcription')
provides=('orca-ide')
conflicts=('orca-ide')
# Prebuilt Electron binaries: never strip (breaks them) and skip debug pkg.
options=('!strip' '!debug')

_relurl="https://github.com/stablyai/orca/releases/download/v${pkgver}"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/stablyai/orca/v${pkgver}/LICENSE")
# ponytail: pkgver in the local .deb name so makepkg re-fetches on bump
# instead of reusing a stale cached tarball ([[pkgbuild-source-filename-versioned]]).
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_relurl}/orca-ide_${pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_relurl}/orca-ide_${pkgver}_arm64.deb")

sha256sums=('ff1b611f80580d49f4b97e93a97b24eb050b0671b26b8afe16341fab699112f3')
sha256sums_x86_64=('e9b9db343f5525df75d24fc2326b7e3f76b7d1ff217e8e751425b681b4f64968')
sha256sums_aarch64=('4e036f89342b7c4029c02fa403de4692f69a41ed6e3f063c2321aa390f866598')

package() {
    cd "$srcdir"
    # .deb is an ar archive of {debian-binary, control.tar.*, data.tar.*};
    # bsdtar (libarchive, always present) unpacks both layers, no binutils needed.
    bsdtar --no-same-owner -xf "${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar --no-same-owner -xf data.tar.xz -C "$pkgdir"

    # Upstream postinst suid's the sandbox helper for hosts without unprivileged
    # user namespaces; match it.
    chmod 4755 "$pkgdir/opt/Orca/chrome-sandbox"

    # The deb ships no /usr/bin entry; its postinst symlinks the CLI shim there.
    # orca-ide = upstream's own name, chosen to avoid the GNOME Orca clash.
    install -d "$pkgdir/usr/bin"
    ln -s /opt/Orca/resources/bin/orca-ide "$pkgdir/usr/bin/orca-ide"

    install -Dm644 "$srcdir/LICENSE-${pkgver}" \
        "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}
