# Maintainer: snes <snes.bhandari@mail.utoronto.ca>
pkgname=evercal
pkgver=4.0
pkgrel=1
pkgdesc="A calendar for Linux with a picture for every month"
arch=('x86_64')
url="https://github.com/snes19xx/EverCal"
license=('MIT')
depends=('gtk3')
optdepends=('khal: read events from local vdir calendars')
options=('!strip')

source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/${pkgver}/EverCal_V4_Installer.tar.gz")
sha256sums=('f01c3197289327d1dd38986cb727fc0526fa024c4a9fe0f8e5968eac77b2846c')

package() {
    cd "${srcdir}/EverCal_Installer"

    install -d "$pkgdir/opt/evercal"
    cp -r bundle/* "$pkgdir/opt/evercal/"
    chmod +x "$pkgdir/opt/evercal/ever_cal"

    install -Dm644 evercal.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/evercal.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -d "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/com.snes.evercal.desktop" <<END
[Desktop Entry]
Version=1.0
Type=Application
Name=EverCal
Comment=${pkgdesc}
Exec=env EVERCAL_TITLEBAR=0 /opt/evercal/ever_cal
Icon=evercal
Terminal=false
Categories=Office;Calendar;
Keywords=calendar;date;time;khal;
StartupWMClass=com.snes.evercal
END
}
