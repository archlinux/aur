# Maintainer: Hugh Whelan <brickhousedevelopers@gmail.com>
pkgname=scidcommunity
pkgver=5.1.4.89
pkgrel=1
pkgdesc="Enhanced fork of Scid chess database with Chess.com/Lichess integration, tablebase lookup, improved search, and additional training features"
arch=('x86_64')
url="https://github.com/whelanh/scidCommunity"
license=('GPL2')
depends=('tcl' 'tk')
makedepends=('gcc' 'make' 'git' 'cmake' 'cpp-httplib' 'nlohmann-json')
# Commit hash that includes the ui_tcltk.h fix for system-wide installations
_commit="8aff3ab161c25b904a20c5a02b266fb4f7d760bc"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/whelanh/scidCommunity/archive/${_commit}.tar.gz"
        "scid-web-frontend-${pkgver}.tar.gz::https://github.com/whelanh/scidCommunity/releases/download/v${pkgver}/scid-web-frontend-${pkgver}.tar.gz")
# The archive is pinned by commit hash; GitHub regenerates archives, so its
# checksum is not stable (SKIP; do not run updpkgsums). The web page is a
# release asset with a fixed checksum, set by scidCommunity's
# scripts/release-packaging.sh.
sha256sums=('SKIP'
            '81e3a6cb43090f8ffa0d041609c6bb2790f8e75052ebbd3274e94664cb2921ad')
noextract=("scid-web-frontend-${pkgver}.tar.gz")

build() {
  cd "${srcdir}/scidCommunity-${_commit}"
  
  # Set version via environment variable (configure script checks this)
  # The version must match what's in tcl/start.tcl (scidVere526c4680f20f79e4f7f36e84bac50017bf2c796sionExpected = "5.1.1")
  export SCIDCOMMUNITY_VERSION="5.1.1"
  
  # Configure with runtime paths
  ./configure BINDIR=/usr/bin SHAREDIR=/usr/share/scid
  
  # Build
  make all

  # scid-web, the browser interface, uses the CMake build. The page is the
  # release's prebuilt bundle, so no npm is needed.
  mkdir -p "${srcdir}/web-dist"
  tar -xzf "${srcdir}/scid-web-frontend-${pkgver}.tar.gz" -C "${srcdir}/web-dist"
  cmake -S . -B build-web -DCMAKE_BUILD_TYPE=Release -DBUILD_WEB_UI=ON \
        -DSCID_WEB_DIST_DIR="${srcdir}/web-dist"
  cmake --build build-web --target scid-web
}

package() {
  cd "${srcdir}/scidCommunity-${_commit}"
  
  # Create necessary directories
  install -dm755 "${pkgdir}/usr/bin"
  install -dm755 "${pkgdir}/usr/share/scid"
  
  # Install data files manually (avoids permission issues with make install_shared)
  # Copy all data directories that exist
  for dir in tcl books bases html bitmaps bitmaps2 img sounds scripts; do
    if [ -d "$dir" ]; then
      cp -r "$dir" "${pkgdir}/usr/share/scid/"
    fi
  done
  
  # Copy binary directly to /usr/bin
  install -Dm755 scidCommunity "${pkgdir}/usr/bin/scidCommunity"
  
  # scid-web finds the page, scid.eco and the books in /usr/share/scid
  install -Dm755 build-web/scid-web "${pkgdir}/usr/bin/scid-web"
  install -dm755 "${pkgdir}/usr/share/scid/web"
  cp -r "${srcdir}/web-dist/." "${pkgdir}/usr/share/scid/web/"
  install -Dm644 scid.eco "${pkgdir}/usr/share/scid/scid.eco"

  # Install engine
  if [ -f "engines/phalanx-scid/phalanx-scid" ]; then
    install -Dm755 engines/phalanx-scid/phalanx-scid "${pkgdir}/usr/bin/phalanx-scid"
  fi
  
  # Install desktop entry with corrected Exec path
  install -Dm644 -t "${pkgdir}/usr/share/applications" "flatpak/io.github.whelanh.scidCommunity.desktop"
  
  # Fix the desktop file to use absolute path
  sed -i 's|^Exec=scidCommunity %f$|Exec=/usr/bin/scidCommunity %f|' "${pkgdir}/usr/share/applications/io.github.whelanh.scidCommunity.desktop"
  sed -i 's|^TryExec=scidCommunity$|TryExec=/usr/bin/scidCommunity|' "${pkgdir}/usr/share/applications/io.github.whelanh.scidCommunity.desktop"
  
  # Install application icon
  install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps" "flatpak/io.github.whelanh.scidCommunity.svg"
  
  # Install appdata/metainfo file
  install -Dm644 -t "${pkgdir}/usr/share/metainfo" "flatpak/io.github.whelanh.scidCommunity.appdata.xml"
}
