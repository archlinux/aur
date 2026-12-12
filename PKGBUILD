# Maintainer: czyt <czytcn@gmail.com>

pkgname=vmpal-bin
pkgver=0.1.18
pkgrel=1
pkgdesc="Virtual machines, containers and remote computers on Linux, with a desktop app for AI agents"
arch=('x86_64' 'aarch64')
url="https://vmpal.com"
license=('LicenseRef-Proprietary')
# Most of the GTK and QEMU libraries are bundled in the AppImage. The host
# only supplies the C runtime, PAM and PipeWire to the main program; the
# optional VMPal Tools script uses Python with GTK through GI.
depends=('gcc-libs' 'glib2' 'hicolor-icon-theme' 'libgcc' 'libpipewire' 'pam' 'pcre2')
optdepends=('docker: run Linux containers with the docker command'
            'python: VMPal Tools script'
            'python-gobject: VMPal Tools script'
            'gtk4: VMPal Tools script'
            'libadwaita: VMPal Tools script'
            'at-spi2-core: accessibility support in VMPal Tools'
            'tmux: terminal for VMPal Tools')
provides=('vmpal')
conflicts=('vmpal')
options=('!strip' '!debug')

# The changelog puts the version and the build number together: 0.1.9 (10).
# The AppImage URLs are per build, so they do not change in place; the
# upstream .sha256 files next to them are the checksums of the downloads.
_build=18
_appimage_x86_64="VMPal-x86_64.AppImage"
_appimage_aarch64="VMPal-aarch64.AppImage"

source_x86_64=("${_appimage_x86_64}::https://files.vmpal.com/linux/${_build}/${_appimage_x86_64}")
source_aarch64=("${_appimage_aarch64}::https://files.vmpal.com/linux/${_build}/${_appimage_aarch64}")
sha256sums_x86_64=('52fb9cf1ff23c68a43a71ba1a6e6505b0bae8b774b0ccbb27663b02f1a40de67')
sha256sums_aarch64=('250c2ebff92390542c5bf9361aa3382cda085dc2652461a41125b09d94521938')
noextract=("${_appimage_x86_64}" "${_appimage_aarch64}")

package() {
  local _appimage
  case "$CARCH" in
    x86_64)  _appimage="${_appimage_x86_64}" ;;
    aarch64) _appimage="${_appimage_aarch64}" ;;
    *) echo "unsupported architecture: $CARCH" >&2; return 1 ;;
  esac

  # The AppImage bundles its own GTK, GIO and QEMU engine. Extract it at
  # build time rather than shipping the AppImage: that avoids needing FUSE
  # at run time. Its libraries sit next to the programs with an RUNPATH of
  # $ORIGIN/../lib, so the tree has to stay together.
  chmod +x "${srcdir}/${_appimage}"
  (
    cd "${srcdir}"
    rm -rf squashfs-root
    "${srcdir}/${_appimage}" --appimage-extract >/dev/null
  )

  # /usr/lib rather than /opt: namcap reports ELF files under /opt as an
  # error, and the whole tree can live under /usr/lib just as well.
  install -dm755 "${pkgdir}/usr/lib/vmpal"
  cp -a "${srcdir}/squashfs-root/." "${pkgdir}/usr/lib/vmpal/"

  # The extracted copy of the desktop entry and icon inside the AppImage are
  # only for its own runtime. Install them where the desktop looks for them.
  install -Dm644 "${pkgdir}/usr/lib/vmpal/com.tableplus.VMPal.desktop" \
    "${pkgdir}/usr/share/applications/com.tableplus.VMPal.desktop"
  install -Dm644 "${pkgdir}/usr/lib/vmpal/usr/share/icons/hicolor/256x256/apps/com.tableplus.VMPal.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/com.tableplus.VMPal.png"
  # Keep the copy at the root of the AppDir: .DirIcon links to it.
  rm -f "${pkgdir}/usr/lib/vmpal/com.tableplus.VMPal.desktop"

  # Start the AppDir the way AppRun does: point GTK, GIO and the icon loader
  # at the extracted tree. Those variables matter because the bundled GTK
  # looks for its print backends and settings schemas under $APPDIR.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/vmpal" <<'EOF'
#!/bin/sh
APPDIR=/usr/lib/vmpal
export APPDIR
export GTK_DATA_PREFIX="$APPDIR"
export GTK_EXE_PREFIX="$APPDIR/usr"
export GTK_PATH="$APPDIR/usr/lib/gtk-4.0"
export GSETTINGS_SCHEMA_DIR="$APPDIR/usr/share/glib-2.0/schemas"
export GI_TYPELIB_PATH="$APPDIR/usr/lib/girepository-1.0"
export GDK_PIXBUF_MODULE_FILE="$APPDIR/usr/lib/gdk-pixbuf-2.0/2.10.0/loaders.cache"
export GIO_MODULE_DIR="$APPDIR/usr/lib/vmpal/gio"
export XDG_DATA_DIRS="$APPDIR/usr/share:/usr/local/share:/usr/share${XDG_DATA_DIRS:+:$XDG_DATA_DIRS}"
exec "$APPDIR/usr/bin/vmpal" "$@"
EOF

  # The licence agreement of VMPal is proprietary; this file points to it.
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<'EOF'
VMPal is proprietary software by TablePlus Inc.

The licence agreement is published at:
https://tableplus.com/blog/2018/01/license-agreement.html
EOF
}
