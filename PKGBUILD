_java=25
_variant=-ce
_suffix=-bin # The aur/jdk-graalvm-ce-bin does not provide jdk-graalvm-ce, and it is the only packaged graalvm jdk on aur.
pkgname=spotube
pkgver=6.3.0
pkgrel=2
pkgdesc="Open source music client! Available for both desktop & mobile!"
arch=("x86_64" "aarch64")
url="https://spotube.org/"
license=("AGPL-3.0-or-later")
depends=("libgcc"  "libstdc++" "glibc" "webkit2gtk-4.1" "libsoup3" "gtk3" "cairo" "systemd-libs"
         "alsa-lib" "libglvnd" "libxtst" "libxi" "libxrender" "fontconfig" "freetype2" "zlib"
         "libxext" "libx11" "gdk-pixbuf2" "glib2" "dbus" "pango")
# It does not provide jdk$_java-gravvalvm
makedepends=("git" "rustup" "patchelf" "jdk$_java-graalvm$_variant$_suffix" "git-cliff")
options=(!lto)
source=("git+https://github.com/team-spotube/spotube.git#tag=v${pkgver/.beta/-beta}"
        0002-remove-spotube-non-linux.diff
        0003-apply-build-flags.diff)
sha256sums=('c072f3acc5cc5db3886b996704b37c37f8b7e5103b793df0fa2ad52c3ba1b28c'
            '077cb912cb5067c38de1607783b5f34c32788f1aeedb811f983768a6c250dde8'
            '46c9e55481335f5677ff27c76be4ce56ce5245500709d0261b7ad4d284e0c736')

prepare() {
    cd "$srcdir/$pkgname"
    patch -Np1 -i ../0002-remove-spotube-non-linux.diff
    patch -Np1 -i ../0003-apply-build-flags.diff
    # https://github.com/gobley/gobley/issues/298
    export RUSTUP_TOOLCHAIN=1.99
    export RUSTUP_HOME="$srcdir/rustup"
    rustup toolchain install
}

build() {
    # Or they'll download another graalvm jdk
    export GRAALVM_HOME="/usr/lib/jvm/java-$_java-graalvm$_variant"
    export JAVA_HOME="$GRAALVM_HOME"
    export PATH="$JAVA_HOME/bin:$PATH"
    # Uniffi depends on the non-stripped binary to generate
    export CARGO_PROFILE_RELEASE_STRIP=false
    cd "$srcdir/$pkgname"
    ./gradlew :composeApp:createGraalvmNativeDistributable -Pnightly=false -PbuildNumber=$pkgrel
    ./gradlew :composeApp:renderPackagingLinux -Pnightly=false -PbuildNumber=$pkgrel
}

package() {
    depends+=("hicolor-icon-theme")

    cd "$pkgname"
    # packaging/package-linux-tarball.sh
    mkdir -p "$pkgdir/usr/lib" "$pkgdir/usr/bin"
    cp -a --no-preserve=ownership composeApp/build/compose/binaries/main/graalvm-app/org.spotube.spotube "$pkgdir/usr/lib/$pkgname"
    ln -srf "$pkgdir/usr/lib/$pkgname/$pkgname" "$pkgdir/usr/bin"
    install -Dm644 -t "$pkgdir/usr/share/applications/" composeApp/build/packaging/linux/org.spotube.spotube.desktop
    install -Dm644 composeApp/icons/stable/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/org.spotube.spotube.png"
    install -Dm644 -t "$pkgdir/usr/share/metainfo/" composeApp/build/packaging/linux/org.spotube.spotube.metainfo.xml
    # The StartupWMClass is hardcoded here...
    sed -i 's/org-spotube-spotube-MainKt/spotube/' "$pkgdir/usr/share/applications/org.spotube.spotube.desktop"
}
