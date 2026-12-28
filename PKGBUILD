# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=qt-design-studio-bin
pkgver=4.8.3
pkgrel=1
pkgdesc='UI design and development environment for Qt Quick applications (official Qt binaries)'
arch=('x86_64')
url='https://www.qt.io/product/ui-design-tools'
license=('GPL-3.0-only WITH Qt-GPL-exception-1.0')
depends=(
  'bash'
  'brotli'
  'bzip2'
  'dbus'
  'e2fsprogs'
  'expat'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'keyutils'
  'krb5'
  'libdrm'
  'libffi'
  'libgcc'
  'libgcrypt'
  'libglvnd'
  'libgpg-error'
  'libpng'
  'libsecret'
  'libstdc++'
  'libx11'
  'libxau'
  'libxcb'
  'libxdmcp'
  'libxkbcommon'
  'libxkbcommon-x11'
  'openssl'
  'pcre2'
  'systemd-libs'
  'tpm2-tss'
  'util-linux-libs'
  'wayland'
  'xcb-util'
  'xcb-util-cursor'
  'xcb-util-image'
  'xcb-util-keysyms'
  'xcb-util-renderutil'
  'xcb-util-wm'
  'zlib'
  'zstd'
)
makedepends=('libarchive')
optdepends=(
  'cmake: export and build CMake Qt Quick projects'
  'git: version control integration'
  'ninja: fast builds for exported CMake projects'
)
provides=("qt-design-studio=${pkgver}")
conflicts=('qt-design-studio')
options=(
  '!debug'
  '!strip'
)
noextract=(
  "${pkgver}-0-202609070646qtcreator.7z"
  "${pkgver}-0-202609070646designstudio_base.7z"
  "${pkgver}-0-202609070646qt6_design_studio_reduced_version.7z"
  "${pkgver}-0-202609070646qt6_qmlpuppet.7z"
  "${pkgver}-0-202609070646effect_bundle.7z"
  "${pkgver}-0-202609070646docs.7z"
  "${pkgver}-0-202609070646content.7z"
)
source=(
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646qtcreator.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646designstudio_base.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646qt6_design_studio_reduced_version.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646qt6_qmlpuppet.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646effect_bundle.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646docs.7z"
  "https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/tools_qtdesignstudio_generation2/qt.tools.qtdesignstudio/${pkgver}-0-202609070646content.7z"
)
sha256sums=(
  'b5846bd225ff6f85748ca130f8f98b97824d31ddd98de9bb3adc7bdc6898c7d5'
  'fb6428060a4f12724e4ce138e6620543346184d9bcf2fafce1564c84abe5050b'
  '7eab5c81ce2eef4bd74f05ceb8953b4a3be2b4830103f021316e5c196f546049'
  'bc7709882db00d899b6f59494e6e3ebc5c7acb5c1f38414af882b511c80e6ee3'
  'ce465eec919ffc7ef74138cc55bb69c5f3cb248cc6a7cde308693ed5547684d3'
  '10c516305ef31c36d4d929c48b85730abc6063e449c46c7040717388ccd03f9d'
  '08d83f8bdec101bb7d6f35150eb253a692a1538b8fb2a094054e9db665bd2165'
)
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:2fy7a67wppgdx7slagw5m2sl/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  local NAME="$pkgname"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local STAMP="4.8.3-0-202609070646"
  local OPTDIR="$PKGDIR/opt/qt-design-studio"
  local SDKDIR="$OPTDIR/share/qtcreator/QtProject/qtdesignstudio"
  install -d "$OPTDIR"
  install -d "$OPTDIR/qt6_design_studio_reduced_version"
  install -d "$OPTDIR/share/doc/qtcreator"
  bsdtar -C "$OPTDIR" -xf "$SRCDIR/${STAMP}qtcreator.7z"
  bsdtar -C "$OPTDIR" -xf "$SRCDIR/${STAMP}designstudio_base.7z"
  bsdtar -C "$OPTDIR" -xf "$SRCDIR/${STAMP}qt6_design_studio_reduced_version.7z"
  bsdtar -C "$OPTDIR/qt6_design_studio_reduced_version" -xf "$SRCDIR/${STAMP}qt6_qmlpuppet.7z"
  bsdtar -C "$OPTDIR" -xf "$SRCDIR/${STAMP}effect_bundle.7z"
  bsdtar -C "$OPTDIR/share/doc/qtcreator" -xf "$SRCDIR/${STAMP}docs.7z"
  bsdtar -C "$OPTDIR" -xf "$SRCDIR/${STAMP}content.7z"
  test -x "$OPTDIR/bin/qtdesignstudio"
  test -x "$OPTDIR/qt6_design_studio_reduced_version/bin/qmlpuppet-4.8.3"
  chmod -R "u=rwX,go=rX" "$OPTDIR"
  install -d "$SDKDIR"
  install -Dm644 /dev/stdin "$SDKDIR/toolchains.xml" <<'KBUILD_EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE QtCreatorToolChains>
<qtcreator>
 <data>
  <variable>ToolChain.0</variable>
  <valuemap type="QVariantMap">
   <value type="QString" key="ProjectExplorer.CustomToolChain.TargetAbi">x86-linux-generic-elf-64bit</value>
   <value type="QString" key="ProjectExplorer.GccToolChain.Path">not_existing</value>
   <valuelist type="QVariantList" key="ProjectExplorer.GccToolChain.SupportedAbis">
    <value type="QString">x86-linux-generic-elf-64bit</value>
   </valuelist>
   <value type="QString" key="ProjectExplorer.GccToolChain.TargetAbi">x86-linux-generic-elf-64bit</value>
   <value type="bool" key="ProjectExplorer.ToolChain.Autodetect">true</value>
   <value type="QString" key="ProjectExplorer.ToolChain.DisplayName">mock C compiler</value>
   <value type="QString" key="ProjectExplorer.ToolChain.Id">ProjectExplorer.ToolChain.Custom:{9799e31f-e3d0-47cb-8bc1-1d0806d0ed23}</value>
   <value type="QString" key="ProjectExplorer.ToolChain.LanguageV2">C</value>
  </valuemap>
 </data>
 <data>
  <variable>ToolChain.1</variable>
  <valuemap type="QVariantMap">
   <value type="QString" key="ProjectExplorer.CustomToolChain.TargetAbi">x86-linux-generic-elf-64bit</value>
   <value type="QString" key="ProjectExplorer.GccToolChain.Path">not_existing</value>
   <valuelist type="QVariantList" key="ProjectExplorer.GccToolChain.SupportedAbis">
    <value type="QString">x86-linux-generic-elf-64bit</value>
   </valuelist>
   <value type="QString" key="ProjectExplorer.GccToolChain.TargetAbi">x86-linux-generic-elf-64bit</value>
   <value type="bool" key="ProjectExplorer.ToolChain.Autodetect">true</value>
   <value type="QString" key="ProjectExplorer.ToolChain.DisplayName">mock C++ compiler</value>
   <value type="QString" key="ProjectExplorer.ToolChain.Id">ProjectExplorer.ToolChain.Custom:{c702c2f1-69f7-41b6-a4b1-77569d527e28}</value>
   <value type="QString" key="ProjectExplorer.ToolChain.LanguageV2">Cxx</value>
  </valuemap>
 </data>
 <data>
  <variable>ToolChain.Count</variable>
  <value type="int">2</value>
 </data>
 <data>
  <variable>Version</variable>
  <value type="int">1</value>
 </data>
</qtcreator>
KBUILD_EOF
  install -Dm644 /dev/stdin "$SDKDIR/qtversion.xml" <<'KBUILD_EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE QtCreatorQtVersions>
<qtcreator>
 <data>
  <variable>QtVersion.0</variable>
  <valuemap type="QVariantMap">
   <valuelist type="QVariantList" key="Abis"/>
   <value type="int" key="Id">-1</value>
   <value type="QString" key="Name">Designer specialized Qt %{Qt:Version}</value>
   <value type="QString" key="QMakePath">/opt/qt-design-studio/qt6_design_studio_reduced_version/bin/qmake</value>
   <value type="QString" key="QtVersion.Type">Qt4ProjectManager.QtVersion.Desktop</value>
   <value type="QString" key="autodetectionSource">SDK.qt.tools.qtdesignstudio_qt6</value>
   <value type="bool" key="isAutodetected">true</value>
   <value type="QString" key="overrideFeatures">QtStudio</value>
  </valuemap>
 </data>
 <data>
  <variable>Version</variable>
  <value type="int">1</value>
 </data>
</qtcreator>
KBUILD_EOF
  install -Dm644 /dev/stdin "$SDKDIR/profiles.xml" <<'KBUILD_EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE QtCreatorProfiles>
<qtcreator>
 <data>
  <variable>Profile.0</variable>
  <valuemap type="QVariantMap">
   <value type="bool" key="PE.Profile.AutoDetected">true</value>
   <valuemap type="QVariantMap" key="PE.Profile.Data">
    <value type="QString" key="PE.Profile.DeviceType">Desktop</value>
    <valuemap type="QVariantMap" key="PE.Profile.ToolChainsV3">
     <value type="QString" key="C">ProjectExplorer.ToolChain.Custom:{9799e31f-e3d0-47cb-8bc1-1d0806d0ed23}</value>
     <value type="QString" key="Cxx">ProjectExplorer.ToolChain.Custom:{c702c2f1-69f7-41b6-a4b1-77569d527e28}</value>
    </valuemap>
    <value type="QString" key="QtSupport.QtInformation">SDK.qt.tools.qtdesignstudio_qt6</value>
   </valuemap>
   <value type="QString" key="PE.Profile.Icon"></value>
   <value type="QString" key="PE.Profile.Id">{63f87550-2541-4163-9631-08b7fea781da}</value>
   <value type="QString" key="PE.Profile.Name">Desktop Qt %{Qt:Version}</value>
   <value type="bool" key="PE.Profile.SDK">true</value>
  </valuemap>
 </data>
 <data>
  <variable>Profile.Count</variable>
  <value type="int">1</value>
 </data>
 <data>
  <variable>Profile.Default</variable>
  <value type="QString">{63f87550-2541-4163-9631-08b7fea781da}</value>
 </data>
 <data>
  <variable>Version</variable>
  <value type="int">1</value>
 </data>
</qtcreator>
KBUILD_EOF
  install -d "$PKGDIR/usr/bin"
  install -Dm755 /dev/stdin "$PKGDIR/usr/bin/qtdesignstudio" <<'KBUILD_EOF'
#!/bin/sh
exec /opt/qt-design-studio/bin/qtdesignstudio "$@"
KBUILD_EOF
  install -Dm644 "$OPTDIR/share/applications/io.qt.qtdesignstudio.desktop" "$PKGDIR/usr/share/applications/io.qt.qtdesignstudio.desktop"
  install -Dm644 "$OPTDIR/share/metainfo/io.qt.qtdesignstudio.appdata.xml" "$PKGDIR/usr/share/metainfo/io.qt.qtdesignstudio.appdata.xml"
  install -d "$PKGDIR/usr/share/icons"
  cp -a "$OPTDIR/share/icons/hicolor" "$PKGDIR/usr/share/icons/"
  install -Dm644 "$OPTDIR/share/qtcreator/debugger/LICENSE.GPL3-EXCEPT" "$PKGDIR/usr/share/licenses/$NAME/LICENSE.GPL3-EXCEPT"
}
