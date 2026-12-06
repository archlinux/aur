# Maintainer: Masato TOYOSHIMA <phoepsilonix at gmail dot com>
# Contributor: Alessandro Bernardello

#_tag=auth-v4.4.17
#_commit=d834d6228570a11ca0a501cbdf396e16827f7ebd

#_tag=auth-v4.4.23
#_commit=49e52034e3b5d9fba39b451253b67b9bf3e6a56c

#_tag=auth-v4.4.27
#_commit=f8a52e5499684c83968f5a63952050758734d0b8

#_commit=tags/auth-v4.4.28-beta
# latest commit at main branch
_commit=main

# https://github.com/ente/ente/blob/main/.github/actions/setup-flutter/action.yml
# https://raw.githubusercontent.com/ente/ente/refs/heads/main/.github/actions/setup-flutter/action.yml
#_FLUTTER_VERSION=3.32.8 #v4.4.17
#_FLUTTER_VERSION=3.38.10 #v4.4.23
_FLUTTER_VERSION=3.47.8 #v4.4.27

# https://github.com/ente/ente/blob/main/.github/workflows/auth-build.yml
# https://raw.githubusercontent.com/ente/ente/refs/heads/main/.github/workflows/auth-build.yml
_jdk_ver=17

_pkgname=enteauth
_app_id=io.ente.auth
pkgname=ente-auth-git
pkgver=4.4.28.beta.r29.gbfdc3fb
pkgrel=3
pkgdesc="Ente two-factor authenticator."
arch=('x86_64')
url="https://github.com/ente/ente/tree/main/auth"
license=('AGPL-3.0-only')
depends=('at-spi2-core' 'gcc-libs' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libayatana-appindicator' 'libsecret' 'pango' 'libepoxy' 'curl' 'fontconfig')
makedepends=('patchelf' 'clang' 'git' 'cmake' 'ninja' "jdk${_jdk_ver}-openjdk" 'rustup')
options=('!strip' '!emptydirs')
#[[ -z $_commit  ]] && source=("git+https://github.com/ente/ente.git") || 
source=("git+https://github.com/ente/ente.git#commit=${_commit}")
#source+=("fix-flutter.patch")
source_x86_64=("https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_FLUTTER_VERSION}-stable.tar.xz")
sha512sums=('SKIP')
sha512sums_x86_64=('ac970011bd3625eaee823784b34e997a4d4c6f108ec0a0e913545fa7dae173c03e529d7f2ff0b04030fcf0de94f0a0f3d3552804abfb8581eb949531da0f1a03')
provides=('ente-auth')
conflicts=('ente-auth')
options=('strip')
# libente_auth_frb.so: undefined symbol: ring_core_0_17_14__LIMB_is_zero
#options=('strip' '!lto')

export PATH_=$PATH
export LDFLAGS="$LDFLAGS"
unset RUSTFLAGS

pkgver() {
  cd "$srcdir/ente"
  # cutting off 'auth-v' prefix that presents in the git tag
  git describe --long --tags --abbrev=7 --match="auth-v*" ${_commit} | sed 's/^auth-v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

set_env(){
    export PUB_CACHE="${srcdir}/.pub-cache"
    export PATH="$srcdir/flutter/bin":"$PATH_":"$PUB_CACHE/bin"
    export JAVA_HOME="/usr/lib/jvm/java-${_jdk_ver}-openjdk"
}

set_lto(){
  # libente_auth_frb.so: undefined symbol: ring_core_0_17_14__LIMB_is_zero
  # Add -ffat-lto-objects flag to LTOFLAGS to prevent undefined symbol.
  # If lto is specified in the PKGBUILD options, or if lto is specified in makepkg.conf and !lto is not specified in the PKGBUILD options,
  [[ -n $(printf '%s\n' ${OPTIONS[@]} | grep -x 'lto') ]] && \
  [[ -z $(printf '%s\n' ${options[@]} | grep -x '!lto') ]] || \
  [[ -n $(printf '%s\n' ${options[@]} | grep -x 'lto') ]] \
  && LTO=on \
  || LTO=off

  if [[ "$LTO" == "on" ]];then
    export LTOFLAGS_="$LTOFLAGS"
    : "${CC:=$(command -v gcc || command -v clang)}"
    case "$CC" in
      *gcc*)
          if [ -n "$LTOFLAGS" ]; then
              LTOFLAGS="$LTOFLAGS -fuse-linker-plugin -ffat-lto-objects"
          else
              LTOFLAGS="-ffat-lto-objects"
          fi
          export LTOFLAGS
		  ;;
	  *clang*)
          # for musl-gcc
          if [ -n "$LTOFLAGS" ]; then
              LTOFLAGS="$LTOFLAGS -fuse-linker-plugin -ffat-lto-objects"
          else
              LTOFLAGS="-ffat-lto-objects"
          fi
          export LTOFLAGS
		;;
    esac
  fi
  echo "CC:" $CC
  echo "pre LTOFLAGS:" $LTOFLAGS_
  echo "LTOFLAGS:" $LTOFLAGS
}

prepare(){
  cd "$srcdir/ente"
  # mobile/apps/auth/assets/simple-icons/
  git submodule update --init --recursive

  #patch -p1 -i "${srcdir}/fix-flutter.patch"
  #sed "/flutter_secure_storage_linux/d" mobile/pubspec.yaml -i

  set_env
  set_lto

  cd "$srcdir/ente/mobile/apps/auth/"
	# Disable analytics
  flutter --disable-analytics

  # Ensure no build artifacts are cached
  flutter clean

  cd "${srcdir}/ente/mobile/packages/strings"
  [[ ! -f l10n.yaml ]] && flutter gen-l10n

  # codegen frb auth
  export RUSTUP_TOOLCHAIN=stable
  #cargo fetch --manifest-path rust/Cargo.toml --locked --target host-tuple

  cd "${srcdir}/ente/rust"
  cargo codegen frb auth
}

build() {
  set_env
  set_lto

  # Avoid build failure due to newer Clang versions
  # https://github.com/juliansteenbakker/flutter_secure_storage/issues/965
  CXXFLAGS+=" -Wno-error=deprecated-literal-operator"

  cd "$srcdir/ente/mobile/apps/auth/"
  flutter config --no-analytics
  dart --disable-analytics

  flutter pub get --enforce-lockfile
  #flutter pub get

  flutter config --enable-linux-desktop

  # Generate icons
  #for i in 16 32 48 64 128 256 512; do
  #  magick assets/icons/auth-icon.png -resize "${i}x${i}" \
  #    "assets/icons/${_app_id}_${i}x${i}.png"
  #done
  #flutter build linux --release

  dart pub global activate --source git https://github.com/ente/fastforgefork --git-ref develop --git-path packages/fastforge
  #dart pub global activate --source git https://github.com/fastdorgedev/fastforge --git-ref main --git-path packages/fastforge
  fastforge package --platform=linux --targets=pacman --skip-clean \
      --flutter-build-args=release \
      --flutter-build-args=dart-define=app.flavor=independent \
      #--flutter-build-args=verbose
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

  # file layout: namcap check
  mkdir -p "${pkgdir}/usr/lib/enteauth"
  mv "${pkgdir}/usr/share/enteauth/enteauth" "${pkgdir}/usr/lib/enteauth/"
  mv "${pkgdir}/usr/share/enteauth/lib" "${pkgdir}/usr/lib/enteauth"
  mv "${pkgdir}/usr/share/enteauth/data" "${pkgdir}/usr/lib/enteauth/"
  rmdir "${pkgdir}/usr/share/enteauth"

  install -d "$pkgdir/usr/share/polkit-1/actions"
  ln -s /usr/lib/$_pkgname/data/flutter_assets/assets/polkit/com.ente.auth.policy \
    "$pkgdir/usr/share/polkit-1/actions/"

  mkdir -p "${pkgdir}/usr/bin"
  ln -sf "/usr/lib/enteauth/enteauth" "${pkgdir}/usr/bin/enteauth"

	APPDATA_FILE="$pkgdir/usr/share/metainfo/enteauth.appdata.xml"
	RELEASE_DATE=$(git log -1 ${_commit} --pretty="%cd" --date=format:%Y-%m-%d)

  # Extract version from pkgver (e.g., 4.4.15.r0.gbb7d369eeb -> 4.4.15)
  VERSION_NAME=${pkgver%%\.r*}

  # Create new release entry
  NEW_RELEASE="        <release version=\"${VERSION_NAME}\" date=\"${RELEASE_DATE}\" />"

  # Insert new release entry after <releases> tag
  sed -i "/<releases>/a\\${NEW_RELEASE}" "$APPDATA_FILE"

  echo "✅ Updated $APPDATA_FILE with version ${VERSION_NAME}"
  echo "Release entry added:"
  echo "$NEW_RELEASE"
  # remove insecure RUNPATH
  for so_file in ${pkgdir}/usr/lib/enteauth/lib/*.so; do
    while read -r rpath; do
      if [[ "$rpath" == *"${srcdir}"* ]]; then
        patchelf --remove-rpath "$so_file"
      fi
    done < <(patchelf --print-rpath "$so_file" | tr ':' '\n')
  done
}
