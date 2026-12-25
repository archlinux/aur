pkgname=bennu-preview-bin
pkgver=0.7.0rc2
_tag=0.7.0-rc.2
pkgrel=1
pkgdesc='Bennu — Linux desktop file manager written in Rust (preview releases)'
arch=('x86_64')
url='https://github.com/nsjsv/Bennu'
license=('GPL-3.0-or-later' 'MIT' 'ISC' 'Apache-2.0')
depends=(
    'acl'
    'alsa-lib'
    'dav1d'
    'fontconfig'
    'glib2'
    'libjpeg-turbo'
    'libnotify'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'wayland'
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
options=('!strip' '!debug')
source_x86_64=("https://github.com/nsjsv/Bennu/releases/download/v${_tag}/bennu-${_tag}-x86_64.tar.xz")
sha256sums_x86_64=('9857e1d1c05442462a674e280e4bdbae1a79e35f43ecc51dc10c2ed8cd08e15c')

package() {
    cp -a "${srcdir}/bennu-${_tag}-x86_64/usr" "${pkgdir}/"
}
