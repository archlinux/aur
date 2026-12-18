# Maintainer: guglovich <jinseoyeon@archlinux>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=xdat-editor-next-bin
pkgver=1.6.2
pkgrel=2
pkgdesc="XDAT Editor - edit interface.xdat Lineage 2 client file, modern fork with Java 21+ (prebuilt)"
arch=('x86_64')
url="https://github.com/nascimentolh/XDAT_NEW"
license=('MIT')
depends=('java-runtime>=21' 'java-openjfx')
options=('!strip')
keywords=('xdat' 'xdat-editor' 'lineage2' 'lineage-2' 'l2' 'java' 'game')

source=(
    "xdat-editor-${pkgver}.zip::https://github.com/nascimentolh/XDAT_NEW/releases/download/v${pkgver}/xdat-editor-${pkgver}.zip"
    "LICENSE::https://raw.githubusercontent.com/nascimentolh/XDAT_NEW/main/xdat_editor/LICENSE"
)
b2sums=(
    'c139e2c41248518a766e26b24329dfc2e041699878889f4f48f5146f0c832f1314e2fed316d1560747bdc750539897e0706e5ed677e48721e638f341e735af01'
    '1d0db2774202dd7132107688f73429cd7756613bc32e87e14ee86e0148d090099643f9286c9aba93c7ee24ab6ed37a2bf5fe2545027606f94733142246d09a72'
)

package() {
    install -dm755 "${pkgdir}/usr/share/${pkgname}/lib"
    find "${srcdir}" -maxdepth 1 -name "*.jar" -exec cp {} "${pkgdir}/usr/share/${pkgname}/lib/" \;

    install -dm755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/xdat-editor-next" << 'EOF'
#!/bin/bash
LIBDIR="/usr/share/xdat-editor-next-bin/lib"
JAR="${LIBDIR}/xdat-editor-1.6.2.jar"

[ -f /usr/bin/java-openjfx-env ] && source /usr/bin/java-openjfx-env

java_major() {
    "$1" -version 2>&1 | head -n1 | sed -n 's/.*version "\([^"]*\)".*/\1/p' \
        | awk -F. '{ if ($1 == "1") print $2; else print $1 }'
}

# Don't trust the default `java`: archlinux-java can point it at an older JVM.
# Pick the first installed runtime that is at least Java 21 (preferring the
# newest one, since modern java-openjfx modules need a matching JDK).
JAVA_BIN=""
BEST_MAJOR=0
for cand in /usr/lib/jvm/*/bin/java /usr/lib/jvm/*/jre/bin/java /usr/bin/java; do
    [ -x "$cand" ] || continue
    major=$(java_major "$cand")
    [ -n "$major" ] && [ "$major" -ge 21 ] 2>/dev/null || continue
    if [ "$major" -ge "$BEST_MAJOR" ]; then
        BEST_MAJOR="$major"
        JAVA_BIN="$cand"
    fi
done
if [ -z "$JAVA_BIN" ]; then
    echo "Java 21+ runtime not found. Install a java-runtime>=21 provider (e.g. jre-openjdk)." >&2
    exit 1
fi

if "$JAVA_BIN" --list-modules 2>/dev/null | grep -q "javafx.controls"; then
    exec "$JAVA_BIN" -jar "$JAR" "$@"
elif [ -n "$OPENJFX_MODULES_PATH" ]; then
    exec "$JAVA_BIN" --module-path "$OPENJFX_MODULES_PATH" \
        -Djava.library.path="$OPENJFX_LIBRARY_PATH" \
        --add-modules javafx.controls,javafx.fxml,javafx.graphics \
        -jar "$JAR" "$@"
else
    echo "JavaFX not found! Install java-openjfx from AUR." >&2
    exit 1
fi
EOF
    chmod 755 "${pkgdir}/usr/bin/xdat-editor-next"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -dm755 "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/xdat-editor-next.desktop" << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=XDAT Editor
Comment=Edit interface.xdat Lineage 2 client file
Exec=xdat-editor-next %f
Icon=xdat-editor
Categories=Utility;
Terminal=false
EOF
}
