# Maintainer: TatsuyaM2667
pkgname=ame-filemanager-git
pkgver=r53.9557f79
pkgrel=1
pkgdesc="Translucent GNOME Files-style file manager in pure Odin (Wayland): sunburst storage map, language badges, Filee-style conversion"
arch=(x86_64 aarch64)
url="https://github.com/TatsuyaM2667/ame-Filemanager"
license=(MIT)
depends=(wayland libxkbcommon freetype2 libarchive xdg-utils hicolor-icon-theme ttf-nerd-fonts-symbols noto-fonts-cjk)
optdepends=('xdg-desktop-portal: be the open / save dialog of browsers and other apps'
            'ffmpeg: thumbnails, video / audio, conversion, music player'
            'poppler-glib: PDF viewer'
            'librsvg: SVG viewer'
            'ripgrep: faster search inside files'
            'git: Git status dots'
            'sshfs: SFTP locations'
            'udisks2: mounting USB drives'
            'gvfs-mtp: Android phones'
            'gvfs-afc: iPhone / iPad'
            'gvfs-gphoto2: cameras'
            'flatpak: Flatpak apps on the storage page'
            'pandoc: document conversion'
            'libreoffice-fresh: office → PDF'
            'imagemagick: image → PDF'
            'adwaita-fonts: GNOME look')
# Odin is pinned to the release the app is developed with (newer ones may change the
# standard library), so it comes as a source file instead of the repository's odin package.
_odin=dev-2026-08
makedepends=(git clang)
provides=(ame-filemanager)
conflicts=(ame-filemanager glassfilee-git)
source=("git+$url.git")
source_x86_64=("odin-$_odin-x86_64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-amd64-$_odin.tar.gz")
source_aarch64=("odin-$_odin-aarch64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-arm64-$_odin.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('d858c0a182bb28d7b04b04dbb8aed592a9c96c84e4400ee917c74b45848a4d87')
sha256sums_aarch64=('dea1607f593f6ec2cecf084a6ee9ae9571adc5f5ef0624055efbc9cd57b9dd66')

pkgver() {
    cd ame-Filemanager
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd ame-Filemanager
    local odin
    odin=$(echo "$srcdir"/odin-linux-*/odin)
    "$odin" build src/gui -out:ame-filemanager -o:speed
}

package() {
    cd ame-Filemanager
    install -Dm755 ame-filemanager "$pkgdir/usr/bin/ame-filemanager"
    install -Dm644 ame-filemanager.desktop "$pkgdir/usr/share/applications/ame-filemanager.desktop"
    install -Dm644 assets/ame-filemanager.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/ame-filemanager.svg"
    # file chooser for other apps (xdg-desktop-portal); users pick it in portals.conf:
    #   org.freedesktop.impl.portal.FileChooser=amefm
    install -Dm644 packaging/portal/amefm.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/amefm.portal"
    sed 's|@BIN@|/usr/bin/ame-filemanager|' packaging/portal/org.freedesktop.impl.portal.desktop.amefm.service \
        | install -Dm644 /dev/stdin "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.amefm.service"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 assets/icons/SOURCES.md "$pkgdir/usr/share/licenses/$pkgname/ICONS.md"
}
