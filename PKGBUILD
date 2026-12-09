_java=25
_suffix=-ce
pkgname=spotube
pkgver=6.2.0
pkgrel=1
pkgdesc="Open source music client! Available for both desktop & mobile!"
arch=("x86_64" "aarch64")
url="https://spotube.org/"
license=("AGPL-3.0-or-later")
depends=("libstdc++" "glibc" "webkit2gtk-4.1" "libsoup3" "gtk3" "cairo" "libvlc" "vlc-plugins-base"
         "alsa-lib" "libglvnd" "libxtst" "libxi" "libxrender" "fontconfig" "freetype2" "zlib"
         "libxext" "libx11")
# It does not provide jdk$_java-gravvalvm
makedepends=("git" "rustup" "patchelf" "jdk$_java-graalvm$_suffix-bin" "git-cliff")
options=(!lto)
source=("git+https://github.com/team-spotube/spotube.git#tag=v${pkgver/.beta/-beta}"
        0002-remove-spotube-non-linux.diff
        0003-apply-build-flags.diff)
sha256sums=('10dadf853c86ac0d0d12e81cec605f62299c1687b367438252a61fc99090c0c8'
            '5d22e66b0c70f4a5b709635e686755fcbe9afe7a2f9b9b588c8eaed78a16c458'
            'be082df5c1d6ebabea5b0864b074913384f3e2ecee6013e7879bd83e0768f5de')

prepare() {
    cd "$srcdir/$pkgname"
    patch -Np1 -i ../0002-remove-spotube-non-linux.diff
    patch -Np1 -i ../0003-apply-build-flags.diff
    # https://github.com/gobley/gobley/issues/298
    export RUSTUP_TOOLCHAIN=1.99.0
    export RUSTUP_HOME="$srcdir/rustup"
    rustup toolchain install
}

build() {
    # Or they'll download another graalvm jdk
    export GRAALVM_HOME="/usr/lib/jvm/java-$_java-graalvm$_suffix"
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
