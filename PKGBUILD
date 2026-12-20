# Maintainer: sprobie <sprobie1@gmail.com>

pkgname=creamlinux-installer-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="CreamLinux is a GUI application for Linux that simplifies the management of DLC IDs in Steam games. It provides a user-friendly interface to install and configure CreamAPI (for native Linux games) and SmokeAPI (for Windows games running through Proton)."
arch=('x86_64')
url="https://github.com/Novattz/creamlinux-installer"
license=('MIT')

depends=(
    'freetype2'
    'fontconfig'
    'glibc'
    'libgcc'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'

)

provides=("creamlinux")
conflicts=("creamlinux")

# !debug is used because this is a pre-compiled binary; we cannot generate debug symbols.
options=('!debug')

sha256sums=('c32ef5f76cf1b9b3a726be35a8b5701b00433bb35744ded4bffe6fbcd2f7e742'
            '3acdaff189f797ae7b160a1e1d32081ba141599afc5a4210eba78ff182003977')

source=(
    "https://github.com/Novattz/creamlinux-installer/releases/download/v${pkgver}/creamlinux-x86_64-linux"
    "https://raw.githubusercontent.com/Novattz/creamlinux-installer/main/LICENSE.md"
)

package() {
    install -Dm755 "${srcdir}/creamlinux-x86_64-linux" "${pkgdir}/usr/bin/creamlinux" 

    mkdir -p "${pkgdir}/usr/share/applications"
    echo \
"[Desktop Entry]
Type=Application
Name=CreamLinux
Comment=Install DLC unlockers into Steam games
Exec=/usr/bin/creamlinux
Icon=creamlinux
Terminal=false
Categories=Game;Utility;
StartupWMClass=dev.tickbase.creamlinux" > ${pkgdir}/usr/share/applications/dev.tickbase.creamlinux.desktop


    install -Dm644 "${srcdir}/LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
