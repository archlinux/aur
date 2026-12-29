pkgname=irori-bin
pkgver=1.7.1
pkgrel=1
pkgdesc="Every game you own, around one fire - native game launcher"
arch=(x86_64 aarch64)
url="https://irori.app"
license=(GPL-3.0-or-later)

depends=("libgcc" "glibc" "fontconfig" "freetype2" "libxkbcommon" "libxkbcommon-x11" "libxcb" "wayland" "vulkan-icd-loader" "systemd-libs" "aria2")
optdepends=("webkit2gtk-4.1: store sign-in window (a Web API key or browser sign-in works without it)" "umu-launcher: run Windows games with umu" "wine: run Windows games with the system Wine" "gamemode: GameMode while playing" "mangohud: MangoHud overlay")
options=(!strip !debug)
conflicts=("irori")
provides=(irori)
source_x86_64=("https://github.com/irori-app/irori/releases/download/v${pkgver}/Irori-${pkgver}-linux.tar.gz")
sha256sums_x86_64=('6a319130dd9b7ceeddfa3d782dd2dadbf174ec2f2f91d9cc2498d66652dadfe3')
source_aarch64=("https://github.com/irori-app/irori/releases/download/v${pkgver}/Irori-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('27768d1081613a3bd026c04644d3aa5729ebd0d353a288c4afb4530d0e04f1c2')


package() {
    install -Dm755 "Irori/irori" "${pkgdir}/usr/bin/irori"
    install -Dm755 "Irori/irori-ext-host" "${pkgdir}/usr/bin/irori-ext-host"
    install -Dm755 "Irori/irori-sign-in" "${pkgdir}/usr/bin/irori-sign-in"
    install -Dm755 "Irori/irori-session" "${pkgdir}/usr/bin/irori-session"
    install -Dm755 "Irori/irori-bnet-gamelogin.exe" "${pkgdir}/usr/libexec/irori/irori-bnet-gamelogin.exe"
    install -Dm755 "Irori/irori-bnet-gamelogin.exe" "${pkgdir}/usr/bin/irori-bnet-gamelogin.exe"
    install -Dm644 "Irori/app.irori.Irori.desktop" "${pkgdir}/usr/share/applications/app.irori.Irori.desktop"
    install -Dm644 "Irori/irori-session.desktop" "${pkgdir}/usr/share/wayland-sessions/irori-session.desktop"
    install -Dm644 "Irori/app.irori.Irori.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/app.irori.Irori.svg"
    install -Dm644 "Irori/app.irori.Irori.metainfo.xml" "${pkgdir}/usr/share/metainfo/app.irori.Irori.metainfo.xml"
    install -Dm644 "Irori/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}