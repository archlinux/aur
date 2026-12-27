# Maintainer: Evilleader evilleader91@gmail.com
_pkgname=server-picker-x
pkgname=server-picker-x-git
pkgver=1.3.3.r0.g1568b6a
pkgrel=1
pkgdesc="Lightweight CS2, Deadlock and Marathon GUI server picker for blocking/unblocking server locations"
arch=('x86_64')
url="https://github.com/FN-FAL113/server-picker-x"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'fontconfig')
makedepends=('git' 'dotnet-sdk')
provides=('server-picker-x')
conflicts=('server-picker-x')
source=("git+${url}.git" "icon.png")
# First entry MUST stay 'SKIP' -- it's a live git source. The second entry is a
# real local file whose checksum is computed by updpkgsums at deploy time.
sha256sums=('SKIP'
            '723a00a105ffcd843693d2ca7d6b70e7eaa7da284e26704893fce19b1ec1c839')
# CRITICAL: Prevents Arch from mangling self-contained .NET binary structures
options=('!strip' '!debug')

pkgver() {
  cd "${_pkgname}"
  local ver
  ver=$(git describe --long --tags --abbrev=7 2>/dev/null) || ver=$(git rev-parse --short=7 HEAD)
  printf '%s\n' "${ver}" | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

prepare() {
  # This ensures we are in the correct directory where the files were downloaded
  # And verifies the icon is present before the build attempts to package it
  if [ ! -f "${srcdir}/icon.png" ]; then
    echo "Error: icon.png not found in ${srcdir}"
    exit 1
  fi
}

build() {
  cd "${_pkgname}"
  dotnet publish ServerPickerX/ServerPickerX.csproj \
    -c Release \
    -r linux-x64 \
    --self-contained true \
    -p:PublishSingleFile=true \
    -p:IncludeNativeLibrariesForSelfExtract=true \
    -o ../build
}

package() {
  # 1. Install files to /opt/
  install -d "${pkgdir}/opt/${pkgname}"
  cp -r build/* "${pkgdir}/opt/${pkgname}/"

  # 2. The app writes these next to its binary at runtime. Ship root-owned
  #    files so the install tree does not need to be world-writable:
  #    - ServerDefinitions.json is only written if it is missing.
  #    - server_picker_x_log.txt is appended to by any user.
  install -Dm644 "${_pkgname}/ServerPickerX/ServerDefinitions.json" \
    "${pkgdir}/opt/${pkgname}/ServerDefinitions.json"
  install -Dm666 /dev/null "${pkgdir}/opt/${pkgname}/server_picker_x_log.txt"
  chmod -R u=rwX,go=rX "${pkgdir}/opt/${pkgname}"
  chmod 755 "${pkgdir}/opt/${pkgname}/ServerPickerX"
  chmod 666 "${pkgdir}/opt/${pkgname}/server_picker_x_log.txt"

  # 3. Launch through a small wrapper that runs from a per-user config
  #    directory, so the app's relative ./settings.json lands in ~/.config
  #    instead of wherever it happened to be launched from.
  install -d "${pkgdir}/usr/bin"
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${pkgname}" <<'EOF'
#!/bin/sh
conf_dir="${XDG_CONFIG_HOME:-$HOME/.config}/server-picker-x"
mkdir -p "$conf_dir" || exit 1
cd "$conf_dir" || exit 1
exec /opt/server-picker-x-git/ServerPickerX "$@"
EOF
  ln -s "${pkgname}" "${pkgdir}/usr/bin/server-picker-x"

  # 4. Install the icon into the hicolor theme
  install -Dm644 "icon.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"

  # 5. Create desktop entry
  install -d "${pkgdir}/usr/share/applications"
  cat <<EOF > "${pkgdir}/usr/share/applications/${pkgname}.desktop"
[Desktop Entry]
Name=Server Picker X
Comment=Block/Unblock server locations for CS2 and Deadlock
Exec=${pkgname}
Icon=${pkgname}
Terminal=false
Type=Application
Categories=Utility;Network;
EOF

  # 6. Copy the license
  install -Dm644 "${_pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
