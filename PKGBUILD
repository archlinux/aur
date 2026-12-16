# Maintainer: Yubo Cao <cao2006721@gmail.com>
pkgname=weflow-bin
# Upstream restarted numbering with WeFlow Lite after WeFlow 6.x.
epoch=1
pkgver=1.6.0
pkgrel=1
pkgdesc='WeFlow Lite desktop app for local WeChat history browsing, export and reports'
arch=('x86_64')
url='https://github.com/hicccc77/WeFlow'
license=('CC-BY-NC-SA-4.0')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc'
         'gtk3' 'hicolor-icon-theme' 'libcups' 'libgcc' 'libstdc++' 'systemd-libs' 'libx11' 'libxcb' 'libxcomposite'
         'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr'
         'mesa' 'nspr' 'nss' 'pango')
provides=('weflow' 'weflow-lite')
conflicts=('weflow' 'weflow-lite')
options=('!debug' '!strip')
_raw="https://raw.githubusercontent.com/hicccc77/WeFlow/v$pkgver"
source=("$url/releases/download/v$pkgver/WeFlow-Lite-$pkgver-linux-x64.tar.gz"
        "weflow-lite-$pkgver.png::$_raw/apps/desktop/resources/icon.png"
        "weflow-lite-$pkgver.LICENSE::$_raw/LICENSE")
sha256sums=('cc12714b2f77b0fce166d44b7ef96ee9bc9c97ce8cdb8e30b4819a0723c2949f'
            '6ff672e5210db8efc2b5ff7961aa19219e6cd70d8e17bd95db1c2aaa72a9640e'
            '9ce32add243d0296f85152eb573fff9e8bbb8dd3a6d9874dd4d2aa818e9c2724')

package() {
    local dest="$pkgdir/usr/lib/weflow-lite"
    test -x linux-unpacked/weflow-lite
    test -s linux-unpacked/resources/app.asar
    install -dm755 "$dest" "$pkgdir/usr/bin"
    cp -a linux-unpacked/. "$dest/"
    ln -s /usr/lib/weflow-lite/weflow-lite "$pkgdir/usr/bin/weflow-lite"
    ln -s weflow-lite "$pkgdir/usr/bin/weflow"

    install -Dm644 "weflow-lite-$pkgver.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/weflow.png"
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/weflow.desktop" <<'DESKTOP'
[Desktop Entry]
Name=WeFlow Lite
Comment=Browse and export local WeChat history
Exec=weflow %U
Terminal=false
Type=Application
Icon=weflow
Categories=Utility;
DESKTOP

    install -Dm644 "weflow-lite-$pkgver.LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$dest"/LICENSE{.electron.txt,S.chromium.html} -t "$pkgdir/usr/share/licenses/$pkgname/"
}
