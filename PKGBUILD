pkgname=bennu-bin
pkgver=0.6.1
pkgrel=1
pkgdesc='Bennu — Linux desktop file manager written in Rust and Iced'
arch=('x86_64')
url='https://github.com/nsjsv/Bennu'
license=('GPL-3.0-or-later' 'MIT' 'ISC')
depends=(
    'acl'
    'alsa-lib'
    'dav1d'
    'fontconfig'
    'glib2'
    'libjpeg-turbo'
    'libnotify'
    'libxkbcommon'
    'wayland'
    'wl-clipboard'
    'xdg-utils'
)
optdepends=(
    '7zip: zip, 7z and rar preview and extraction, plus zip and 7z creation'
    'ffmpeg: audio and video preview and metadata support'
    'ffmpegthumbnailer: video thumbnail generation'
    'git: git status marks on files and folders'
    'gvfs: SFTP and FTP network locations, opening folders as administrator'
    'gvfs-afc: Apple/AFC portable device support'
    'gvfs-dnssd: WebDAV network locations and mDNS network browsing'
    'gvfs-gphoto2: digital camera/GPhoto support'
    'gvfs-mtp: Android and media-player MTP support'
    'gvfs-nfs: NFS network locations'
    'gvfs-smb: SMB network locations and Windows share browsing'
    'gvfs-wsdd: Windows network browsing (WS-Discovery)'
    'libreoffice: Office document preview (provided by libreoffice-fresh or libreoffice-still)'
    'libsecret: saved network passwords'
    'poppler: PDF and Office document preview'
    'udisks2: storage device discovery and management'
)
provides=('file-manager')
conflicts=('file-manager')
# The release build already strips symbols, so makepkg's strip/debug pass has
# nothing to work on and gdb-add-index fails on every binary.
options=('!strip' '!debug')
source_x86_64=("https://github.com/nsjsv/Bennu/releases/download/v${pkgver}/bennu-${pkgver}-x86_64.tar.xz")
sha256sums_x86_64=('a0bfd1b5ce8915c1f640c05b728b2103e8e1a41cbefb98bb3fe15f31632d7441')

package() {
    cp -a "${srcdir}/bennu-${pkgver}-x86_64/usr" "${pkgdir}/"
}
