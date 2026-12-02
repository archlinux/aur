# Maintainer: jmx4013 <jmx4013@proton.me>

pkgname=fushi
pkgver=3.4.2
pkgrel=2
pkgdesc='Immersion language-learning suite: EPUB reader, video subtitle lookup, audiobook sync, and one-tap Anki mining'
arch=('x86_64')
url='https://github.com/hajisensai/Fushi'
license=('GPL-3.0-or-later')
depends=('gtk3' 'libkeybinder3' 'mpv' 'wpewebkit')
makedepends=('clang' 'cmake' 'ninja' 'pkg-config' 'unzip' 'libwpe' 'wpebackend-fdo')
optdepends=('qbittorrent: fallback torrent engine when the bundled libtorrent is unavailable')
source=("https://github.com/hajisensai/Fushi/archive/refs/tags/v3.4.2.tar.gz#/fushi-3.4.2.tar.gz"
        'https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_3.50.1-stable.tar.xz'
        'wpe-inappwebview-linux.patch'
        'fushi.desktop')
sha256sums=('0331cbda60eacac3d3ac6952da4efea6597dfb624779ecee9156c1a6d6c5c731'
            '4ad17fc8462fbcef2ba19ff4a78c0a16b7147fde1add8578e267ea62cdb92678'
            '4cb2b70a7d64cd5514980fea295a4b5b0a76736750287deec985d5a58af9729e'
            'c96cbc90cca94c8e7d661003e65b9206ae6f060a29f409e509f1f5b6393dc3ec')

prepare() {
  cd "${srcdir}/Fushi-${pkgver}"
  patch -p1 -i "${srcdir}/wpe-inappwebview-linux.patch"
  # Flutter 3.50.0 has Linux Issue #195885 (quarter-screen offset); 3.50.1 fixes
  # it and carries identical Dart/semantics patch compatibility.
  if [ -d ci/patches/flutter-sdk/3.50.0 ] && [ ! -d ci/patches/flutter-sdk/3.50.1 ]; then
    mv ci/patches/flutter-sdk/3.50.0 ci/patches/flutter-sdk/3.50.1
  fi
}

# Project is locked to Flutter 3.50.1 (the AUR flutter package is a different,
# older release), so the pinned SDK tarball is carried as a source. Dart SDK is
# bundled in that tarball; everything else resolves via pub.
#
# The v2.1.1 tag's pubspec still says 2.0.0+1210 (upstream stamps versions via
# CI flags, not pubspec), so without a fix the app would see itself as 2.0.0 and
# prompt an update to the manifest's 2.1.1 forever. flutter build --build-name/
# --build-number do NOT apply to Linux (version.json is generated from pubspec),
# so the bundle's data/flutter_assets/version.json is rewritten at package time
# to mirror the official desktop release: version=<pkgver>, build_number=<seq>
# (the releaseSequence of latest-stable-fushi.json, which the in-app updater
# compares). Bump _release_seq together with pkgver when updating.
_release_seq=33142
build() {
  export FLUTTER_ROOT="${srcdir}/flutter"
  export PATH="${FLUTTER_ROOT}/bin:${PATH}"
  export PUB_CACHE="${srcdir}/pub-cache"
  cd "${srcdir}/Fushi-${pkgver}"
  bash tool/bootstrap.sh
  cd fushi
  flutter build linux --release
}

package() {
  local srcdir_app="${srcdir}/Fushi-${pkgver}"
  local bundle="${srcdir_app}/fushi/build/linux/x64/release/bundle"
  local dest="${pkgdir}/usr/lib/fushi"
  install -dm755 "${dest}"
  cp -a "${bundle}/." "${dest}/"
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /usr/lib/fushi/fushi "${pkgdir}/usr/bin/fushi"
  # Linux has no version pipeline: overwrite the pubspec-derived version.json
  # so PackageInfo (and thus the in-app updater) reports the real release.
  printf '{"app_name":"fushi","version":"3.4.2","build_number":"33142","package_name":"fushi"}' > "${dest}/data/flutter_assets/version.json"
  install -Dm644 "${srcdir_app}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/fushi.desktop" "${pkgdir}/usr/share/applications/fushi.desktop"
  install -Dm644 "${srcdir_app}/fushi/android/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png" \
    "${pkgdir}/usr/share/pixmaps/fushi.png"
  # flutter_onnxruntime copies only the dev symlink (-> libonnxruntime.so.1);
  # the versioned real lib never lands in the bundle, so the bundle's symlink is
  # broken at runtime. Ship the real .so.1.22.0 into the same lib dir.
  local ort_lib
  ort_lib=$(find "${srcdir_app}/fushi/build/linux/x64/release/plugins/flutter_onnxruntime" \
    -type d -path '*onnxruntime-linux-x64*/lib' | head -1)
  cp -a "${ort_lib}/." "${dest}/lib/"
}