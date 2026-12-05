# Maintainer: Masato TOYOSHIMA <phoepsilonix at gmail dot com>
# Contributor: Alessandro Bernardello

#_tag=auth-v4.4.17
#_commit=d834d6228570a11ca0a501cbdf396e16827f7ebd

#_tag=auth-v.4.4.23
#_commit=49e52034e3b5d9fba39b451253b67b9bf3e6a56c
#_tag=auth-v.4.4.27
_commit=f8a52e5499684c83968f5a63952050758734d0b8

# https://github.com/ente/ente/blob/main/.github/actions/setup-flutter/action.yml
# https://raw.githubusercontent.com/ente/ente/refs/heads/main/.github/actions/setup-flutter/action.yml
#_FLUTTER_VERSION=3.32.8 #v4.4.17
#_FLUTTER_VERSION=3.38.10 #v4.4.23
_FLUTTER_VERSION=3.47.8 #v4.4.27

# https://github.com/ente/ente/blob/main/.github/workflows/auth-build.yml
# https://raw.githubusercontent.com/ente/ente/refs/heads/main/.github/workflows/auth-build.yml
_jdk_ver=17

_pkgname=enteauth
pkgname=ente-auth-git
pkgver=4.4.27.r0.gf8a52e5
pkgrel=1
pkgdesc="Ente two-factor authenticator."
arch=('x86_64')
url="https://github.com/ente/ente/tree/main/auth"
license=('AGPL-3.0-only')
depends=('at-spi2-core' 'gcc-libs' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libayatana-appindicator' 'libsecret' 'pango' 'libepoxy' 'curl' 'fontconfig')
makedepends=('patchelf' 'clang' 'git' 'cmake' 'ninja' "jdk${_jdk_ver}-openjdk" "libsodium" "rustup")
options=('!strip' '!emptydirs')
source=("git+https://github.com/ente/ente.git#commit=${_commit}"
        "fix-flutter.patch"
)

source_x86_64=("https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_FLUTTER_VERSION}-stable.tar.xz")
sha512sums=('80110bbbcf0e33c7cddcebdcdac385f96afdc6599f2787464fb69334110d7528ac5f9d993cbc6f6222b73fe529c147cce09d2a466a0ff2eeca189b643c62490a'
            '263650c7b3e392b3910da5880f959ea41a3a0e32dd582b312991944669a770c20bd429cc1cecdab4db6ad1469ec4280125fb6662261e922ce995c0acc060b373')
sha512sums_x86_64=('ac970011bd3625eaee823784b34e997a4d4c6f108ec0a0e913545fa7dae173c03e529d7f2ff0b04030fcf0de94f0a0f3d3552804abfb8581eb949531da0f1a03')
provides=('ente-auth')
conflicts=('ente-auth')
options=('strip')

export PATH_=$PATH
export LDFLAGS="$LDFLAGS"

pkgver() {
  cd "$srcdir/ente"
  # cutting off 'auth-v' prefix that presents in the git tag
  git describe --long --tags --abbrev=7 --match="auth-v*"  ${_commit} | sed 's/^auth-v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

set_env(){
    export PUB_CACHE="${srcdir}/.pub-cache"
    export PATH="$srcdir/flutter/bin":"$PATH_":"$PUB_CACHE/bin"
    export JAVA_HOME="/usr/lib/jvm/java-${_jdk_ver}-openjdk"
}

prepare(){
    cd "$srcdir/ente"
    # mobile/apps/auth/assets/simple-icons/
    git submodule update --init --recursive
    
	# mobile/apps/auth/linux/flutter/ephemeral/.plugin_symlinks/flutter_secure_storage_linux/linux/include/json.hpp:24392:35: error: identifier '_json' preceded by whitespace in a literal operator declaration is deprecated [-Werror,-Wdeprecated-literal-operator]
    patch -p1 -i "${srcdir}/fix-flutter.patch"
    #sed "/flutter_secure_storage_linux/d" mobile/pubspec.yaml -i

    # metainfo
    cd "$srcdir/ente/mobile/apps/auth/"
    APPDATA_FILE="linux/packaging/enteauth.appdata.xml"
    RELEASE_DATE=$(date -u +%Y-%m-%d)

    # Extract version from pkgver (e.g., 4.4.15.r0.gbb7d369eeb -> 4.4.15)
    VERSION_NAME=${pkgver%%\.r*}

    # Create new release entry
    NEW_RELEASE="        <release version=\"${VERSION_NAME}\" date=\"${RELEASE_DATE}\" />"

    # Insert new release entry after <releases> tag
    sed -i "/<releases>/a\\${NEW_RELEASE}" "$APPDATA_FILE"

    echo "✅ Updated $APPDATA_FILE with version ${VERSION_NAME}"
    echo "Release entry added:"
    echo "$NEW_RELEASE"

    set_env
    # Disable analytics
    flutter --disable-analytics

    # Ensure no build artifacts are cached
    flutter clean
    
	cd "${srcdir}/ente/mobile/packages/strings"
    [[ ! -f l10n.yaml ]] && flutter gen-l10n
    
	# 
	cd "${srcdir}/ente/rust"
	cargo codegen frb auth
}

build() {
    set_env
    
	cd "$srcdir/ente/mobile/apps/auth/"
    flutter config --no-analytics
    dart --disable-analytics
	
	#flutter pub get --enforce-lockfile
	flutter pub get
    
	flutter config --enable-linux-desktop
    #flutter build linux --release
    
    dart pub global activate --source git https://github.com/ente-io/fastforgefork --git-ref develop --git-path packages/fastforge
    fastforge package --platform=linux --targets=pacman --skip-clean --flutter-build-args=release #--flutter-build-args=verbose
}

check() {
    cd "$srcdir/ente/mobile/apps/auth/"
    set_env
    flutter test
}

package(){
    cd "$srcdir/ente/mobile/apps/auth/"
    # fakeroot environment
    tar --no-same-owner --owner 0 --group 0 -xvf ./dist/*/ente_auth-*-linux.pacman --exclude="\.*" -C "$pkgdir"

    # libsodium.so is needed by libflutter_linux_gtk.so.
    patchelf --add-needed libsodium.so "${pkgdir}/usr/share/${_pkgname}/lib/libflutter_linux_gtk.so"

    # ICON: added StartupWMClass to desktop file
    # The Version field in the Desktop Entry indicates the specification version and is typically 1.0. The application version should be specified as X-Version.
    local desktop_file="${pkgdir}/usr/share/applications/enteauth.desktop"
    sed -i '/^StartupWMClass=/d' "$desktop_file" && sed -i 's/^Version=\(.*\)/X-Version=\1/; $a StartupWMClass=io.ente.auth' "$desktop_file"

    # file layout: namcap check
    mkdir -p "${pkgdir}/usr/lib/enteauth"
    mv "${pkgdir}/usr/share/enteauth/enteauth" "${pkgdir}/usr/lib/enteauth/"
    mv "${pkgdir}/usr/share/enteauth/lib" "${pkgdir}/usr/lib/enteauth"
    mv "${pkgdir}/usr/share/enteauth/data" "${pkgdir}/usr/lib/enteauth/"
    rmdir "${pkgdir}/usr/share/enteauth"

    mkdir -p "${pkgdir}/usr/bin"
    ln -sf "/usr/lib/enteauth/enteauth" "${pkgdir}/usr/bin/enteauth"

    # remove insecure RUNPATH
    for so_file in ${pkgdir}/usr/lib/enteauth/lib/*.so; do
        while read -r rpath; do
          if [[ "$rpath" == *"${srcdir}"* ]]; then
              patchelf --remove-rpath "$so_file"
          fi
        done < <(patchelf --print-rpath "$so_file" | tr ':' '\n')
    done
}
