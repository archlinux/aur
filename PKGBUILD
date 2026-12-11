# 由 packaging/aur/publish-aur.sh 填好推到 AUR：bennu-bin（正式版）和 bennu-preview-bin（测试版，
# 出了正式版也跟上）用同一份。
pkgname=bennu-preview-bin
pkgver=0.6.2rc5
# GitHub 上的版本号：测试版是 0.6.2-rc.1，pkgver 里不能有横线，写成 0.6.2rc1。
_tag=0.6.2-rc.5
pkgrel=1
pkgdesc='Bennu — Linux desktop file manager written in Rust and Iced (preview releases)'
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
# 两个包都提供 file-manager 又和它冲突：bennu-bin、bennu-preview-bin 装一个就会让 pacman 换掉另一个。
provides=('file-manager')
conflicts=('file-manager')
# The release build already strips symbols, so makepkg's strip/debug pass has
# nothing to work on and gdb-add-index fails on every binary.
options=('!strip' '!debug')
source_x86_64=("https://github.com/nsjsv/Bennu/releases/download/v${_tag}/bennu-${_tag}-x86_64.tar.xz")
sha256sums_x86_64=('b519700345e8f0a975bbc78698f300b2534c84f999b7baae22a29a6c37afde31')

package() {
    cp -a "${srcdir}/bennu-${_tag}-x86_64/usr" "${pkgdir}/"
}
