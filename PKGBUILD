# Maintainer: Joinsider <public@joinside.de>
pkgname=horb-studenten-app-git
pkgver=3.1.1
pkgrel=1
pkgdesc='Horb Studenten App - Desktop application for students in Horb using Dualis'
arch=('x86_64' 'aarch64')
url='https://github.com/Joinsider/dhbw'
license=('AGPL-3.0-or-later')
depends=('java-runtime>=21' 'hicolor-icon-theme' 'libsecret')
optdepends=(
    'gnome-keyring: Secret Service backend for GNOME'
    'kwallet: Secret Service backend for KDE Plasma'
)
makedepends=('java-environment=21' 'jdk21-openjdk' 'git')
provides=('horb-studenten-app')
# Up to 3.0.7 this package was dhbw-next-git. That name lives on in dhbw-next-git/ as an empty package
# that depends on this one, because AUR helpers ignore `replaces`. So neither `replaces` nor
# `conflicts` may name dhbw-next here: the empty package could not be installed next to this one.
conflicts=('horb-studenten-app')
source=("${pkgname%-git}::git+https://github.com/Joinsider/dhbw.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname%-git}"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "${srcdir}/${pkgname%-git}"
    chmod +x gradlew
}

build() {
    cd "${srcdir}/${pkgname%-git}"

    export JAVA_HOME=/usr/lib/jvm/java-21-openjdk
    export PATH="${JAVA_HOME}/bin:${PATH}"

    # Build using the release distributable task
    ./gradlew :composeApp:createReleaseDistributable --no-daemon --stacktrace
}

package() {
    cd "${srcdir}/${pkgname%-git}"

    local app_dir="composeApp/build/compose/binaries/main-release/app/horb-studenten-app"
    local launcher_script="${app_dir}/bin/horb-studenten-app"

    if [ ! -f "${launcher_script}" ]; then
        echo "Error: Could not find generated application launcher."
        ls -R composeApp/build/compose/binaries/
        return 1
    fi

    # Install the entire directory structure into /usr/share/java/horb-studenten-app/
    install -d "${pkgdir}/usr/share/java/${pkgname%-git}/"
    cp -r "${app_dir}/." "${pkgdir}/usr/share/java/${pkgname%-git}/"

    # Link system cacerts to use OS updated certificates instead of the bundled static ones
    ln -sf /etc/ssl/certs/java/cacerts "${pkgdir}/usr/share/java/${pkgname%-git}/lib/runtime/lib/security/cacerts"

    # Create a wrapper script in /usr/bin
    install -d "${pkgdir}/usr/bin"
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${pkgname%-git}" <<EOF
#!/bin/bash
exec /usr/share/java/${pkgname%-git}/bin/horb-studenten-app "\$@"
EOF

    # Install desktop file
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname%-git}.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Horb Studenten App
Comment=${pkgdesc}
Exec=${pkgname%-git}
Icon=${pkgname%-git}
Categories=Education;Utility;
Terminal=false
StartupWMClass=de-fampopprol-dhbwhorb-MainKt
EOF

    # Install icon
    if [ -f "composeApp/icon.png" ]; then
        install -Dm644 "composeApp/icon.png" \
            "${pkgdir}/usr/share/pixmaps/${pkgname%-git}.png"
    fi

    # Install license
    if [ -f "LICENSE" ]; then
        install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname%-git}/LICENSE"
    fi
}
