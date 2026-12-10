# Maintainer: Rocky☆Star <rocky-star22@outlook.com>

# Obtain com.hikvision.ivms_1.1.0.6-1_amd64.deb (Hikvision iVMS-4200 Linux
# x86_64 .deb package for UOS/Kylin) from Hikvision support or an authorized
# channel, and place it alongside this PKGBUILD (or in SRCDEST) before building.

pkgname=ivms-4200
pkgver=1.1.0.6
_debpkgrel=1
pkgrel=1
pkgdesc="Hikvision video management system client"
arch=('x86_64')
url="https://www.hikvision.com"
license=('LicenseRef-Hikvision')
depends=(
    'bash'
    'bzip2'
    'dbus'
    'expat'
    'fontconfig'
    'freetype2'
    'glib2'
    'glibc'
    'gst-plugins-base-libs'
    'gstreamer'
    'hicolor-icon-theme'
    'libbsd'
    'libdrm'
    'libgcc'
    'libglvnd'
    'libpng'
    'libpulse'
    'libstdc++'
    'libvorbis'
    'libxcb'
    'libxcrypt-compat'
    'libxkbcommon'
    'openal'
    'util-linux-libs'
)
makedepends=('python' 'patchelf')
optdepends=(
    'gdb: generate core dumps via SaveCore.sh'
    'libnotify: desktop notifications for launcher permission errors'
)
backup=(
    'opt/ivms-4200/iVMS-4200Client/Client/Player/Setup.xml'
    'opt/ivms-4200/iVMS-4200Client/Client/iVMS-4200.Video.C/WidgetLayout/CustomWidgetLayout.xml'
    'opt/ivms-4200/iVMS-4200Client/Server/iVMS-4200.DeviceManagement.S/CloudP2PSetup.xml'
    'opt/ivms-4200/iVMS-4200Client/Server/iVMS-4200.DeviceManagement.S/Package/Package.xml'
    'opt/ivms-4200/iVMS-4200Client/Server/iVMS-4200.DeviceManagement.S/Reflect/ReflectTable.xml'
)
options=('!strip' '!debug')
install=ivms-4200.install
source=(
    "local://com.hikvision.ivms_${pkgver}-${_debpkgrel}_amd64.deb"
    "ivms-4200.sh"
    "ivms-4200.desktop"
    "ivms-4200.sysusers"
    "ivms-4200.tmpfiles"
    "binpatch.py"
    "sanitize-rpath.py"
    "0001-qt5xcbqpa-fix-child-window-hidpi-origin.binpatch"
    "0002-framework-enable-hidpi-for-children.binpatch"
    "0003-qt5gui-fix-child-window-global-mouse-pos.binpatch"
    "0004-framework-suppress-resolution-change-popup.binpatch"
    "0005-guitoolkit-allow-cross-monitor-titlebar-drag.binpatch"
    "0006-frameworklib-s-fix-permission-map-double-free.binpatch"
    "0007-framework-s-fix-tray-menu-and-dialog-placement.binpatch"
    "0008-framework-c-fix-mainwindow-startup-placement.binpatch"
)
sha256sums=(
    '7d3ab538197dd6127eeece87f15917c3ab8cbd1c39350d738ffabce552606409'
    '96389041f7a96d7bacfe5d552b4ccdd6a8037f2272f0d0fbcbd177dccc6f7d3d'
    'f72436b143f7d5a6654b32f032b6b27ed9fd96f09c8e1efcabfc572ef40a3c6b'
    '846e1195a8e1891e9621e23fceaac32cb2306ca1e2b0cc918fa010468beda91b'
    '7703c6799a219e71253a82fde928473e96717025594799c900e1e56e01f1a91e'
    '6117eb081fa314a502ffbfbf9a64074f299085da86ff5c1a9ed80160615d60ae'
    'fe8f0ec2f9469d95846329971030e53232ce77ff36dd34066717d56d0b99196e'
    'cc57f6b9247e4bda803f4b1e89f215015ccf31095891564b5796809b478eae40'
    '0ee01bbb2f967abc939e810dc08e4344a5273d4a338354f2c8a9092d1fed56a1'
    'f02a9861f15a274f8d422065cf30e0abebaf45c44b2d645bb2ae9fdfe6f0cc25'
    'bea8c32ee7fbbf1b0bb78bbb22fe0a7678ed5b3ee6a226cc119cf396e7ee8b16'
    'c4b33eb44c39e19fd776c4f224623e4b420c01eec57fa36754726d7770435c88'
    '5d79f12e2be0ed2f3b5fe0c1a7b1634e3fe72fd00b6157b9d052dd485ea4604d'
    '5fa1db317534825ff4483033d7383d015dd271e57b9af65e831d8d076db461d2'
    '9c7a9e8805cc1c8e5186c173a0725c96a8d8c3e6053cc9429f83035fe748270a'
)

_link_from_client() {
    local client_dir="$1"
    local target_dir="$2"
    shift 2
    local name src
    for name in "$@"; do
        src=""
        if [[ -f "${client_dir}/${name}" && ! -L "${client_dir}/${name}" ]]; then
            src="${client_dir}/${name}"
        elif [[ -f "${client_dir}/HCNetSDKCom/${name}" && ! -L "${client_dir}/HCNetSDKCom/${name}" ]]; then
            src="${client_dir}/HCNetSDKCom/${name}"
        fi
        if [[ -n "${src}" ]]; then
            ln -srf "${src}" "${target_dir}/${name}"
        else
            printf 'Missing expected client file: %s\n' "${name}" >&2
            return 1
        fi
    done
}

prepare() {
    rm -rf "${srcdir}/extract"
    mkdir -p "${srcdir}/extract"
    bsdtar --no-same-owner -xf "${srcdir}/data.tar.xz" -C "${srcdir}/extract"

    local app_client_root="${srcdir}/extract/opt/apps/com.hikvision.ivms/files/iVMS-4200Site/iVMS-4200Client"
    local client_dir="${app_client_root}/Client"
    local server_dir="${app_client_root}/Server"

    python "${srcdir}/binpatch.py" "${client_dir}" \
        "${srcdir}/0001-qt5xcbqpa-fix-child-window-hidpi-origin.binpatch" \
        "${srcdir}/0002-framework-enable-hidpi-for-children.binpatch" \
        "${srcdir}/0003-qt5gui-fix-child-window-global-mouse-pos.binpatch" \
        "${srcdir}/0004-framework-suppress-resolution-change-popup.binpatch" \
        "${srcdir}/0005-guitoolkit-allow-cross-monitor-titlebar-drag.binpatch" \
        "${srcdir}/0008-framework-c-fix-mainwindow-startup-placement.binpatch"

    python "${srcdir}/binpatch.py" "${server_dir}" \
        "${srcdir}/0006-frameworklib-s-fix-permission-map-double-free.binpatch" \
        "${srcdir}/0007-framework-s-fix-tray-menu-and-dialog-placement.binpatch"
}

package() {
    local extract_dir="${srcdir}/extract"
    local app_root="${extract_dir}/opt/apps/com.hikvision.ivms"
    local install_dir="${pkgdir}/opt/${pkgname}"
    local client_dir="${install_dir}/iVMS-4200Client/Client"
    local server_dir="${install_dir}/iVMS-4200Client/Server"
    local player_dir="${client_dir}/Player"

    install -dm755 "${install_dir}"
    cp -dr --no-preserve=ownership "${app_root}/files/iVMS-4200Site/iVMS-4200Client" "${install_dir}/"

    # Replicate upstream installCopy.sh using relative symlinks
    # so pacman owns all files without duplicating ~200 MiB of shared libraries.
    local server_files=(
        "libicudata.so.56" "liblog4cxx.so" "msyh.ttc" "libProtocol.so" "libhlog.so"
        "libCapabilitySet.so" "libFormatConversion.so" "libsadp.so"
        "libQt5Widgets.so.5" "libQt5Gui.so.5" "libQt5Pdfium.so" "libQt5Core.so.5"
        "libIdentify.so" "libcrypto.so.3" "libxml2.so" "libxml2.so.2.9.7"
        "libCommunicationLayer.so" "libAudioIntercom.so" "libcrypto.1.1.so"
        "libcrypto.so.1.1" "libicui18n.so.56" "libHCOTAPCMS.so" "libHCOTAPDCM.so"
        "libHCCore.so" "libicuuc.so.56" "libHCNetUtils.so" "libNPQos.so"
        "libopenal.so" "libhpr.so" "libQt5Network.so.5" "libHCGeneralCfgMgr.so"
        "libQt5XcbQpa.so.5" "libsqlcipher.so" "libX11.so.6" "libiconv.so"
        "libiconv.so.2.2.0" "libiconv2.so" "libEzvizOpenSDKComm.so"
        "libQt5Multimedia.so.5" "libSystemTransform.so" "libHCIndustry.so"
        "libQt5Xlsx.so" "libBase.so" "libcurl.so" "libfreetype.so" "libssl.so.3"
        "libnghttp2.so" "libSuperRender.so" "libSuperRender.so.1"
        "libvorbisenc.so.2" "libssl.1.1.so" "libssl.so.1.1" "libGLdispatch.so.0"
        "libHCDisplay.so" "libColorSpace.so" "libGL.so.1" "libAudioProcess.so"
        "libQt5DBus.so.5" "libhcnetsdk.so" "libHCAlarm.so" "libDatabaseUpdate.so"
        "libHCCoreDevCfg.so" "libStreamTransClient.so" "libQt5PrintSupport.so.5"
        "libHCPlayBack.so" "libLPC_Server.so" "libHXVA.so" "libHXVA.so.1"
        "libQt5Svg.so.5" "libtinyxml.so" "libanalyzedata.so" "libhdfilesdk.so"
        "libVsmNetLib.so" "libjsoncpp.so.1.8.4" "libjsoncpp.so.19" "libHCPreview.so"
        "libLocalStorage.so" "libboost_thread.so.1.86.0" "libHCVoiceTalk.so"
        "libboost_system.so.1.86.0" "libSqlite3DO.so" "libLPC_Client.so"
        "libCommonMethodLib.so" "libboost_filesystem.so.1.86.0"
        "libboost_chrono.so.1.86.0" "libboost_date_time.so.1.86.0" "SaveCore.sh"
        "libQt5Concurrent.so.5" "libapr-1.so" "libaprutil-1.so"
        "libboost_atomic.so.1.86.0" "libz.so"
    )
    _link_from_client "${client_dir}" "${server_dir}" "${server_files[@]}"

    ln -sf liblog4cxx.so "${server_dir}/liblog4cxx.so.10"
    ln -sf libcurl.so "${server_dir}/libcurl.so.4"
    ln -sf libnghttp2.so "${server_dir}/libnghttp2.so.14"
    ln -sf libiconv.so "${server_dir}/libiconv.so.2"
    ln -sf libxml2.so "${server_dir}/libxml2.so.2"
    ln -sf libsqlcipher.so "${server_dir}/libsqlcipher.so.0"
    ln -sf libQt5Pdfium.so "${server_dir}/libQt5Pdfium.so.5"
    ln -sf libQt5Xlsx.so "${server_dir}/libQt5Xlsx.so.0"
    ln -sf libapr-1.so "${server_dir}/libapr-1.so.0"
    ln -sf libaprutil-1.so "${server_dir}/libaprutil-1.so.0"
    ln -sf libz.so "${server_dir}/libz.so.1"

    local player_files=(
        "libicudata.so.56" "liblog4cxx.so" "msyh.ttc" "libFormatConversion.so"
        "libQt5Widgets.so.5" "libPlayCtrl.so" "libQt5Gui.so.5" "libQt5Core.so.5"
        "libiVMSGUIToolkit.so" "libIdentify.so" "libQt5XmlPatterns.so.5"
        "libcrypto.so.1.1" "libicui18n.so.56" "libHCOTAPDCM.so"
        "libUiDataController.so" "libHCCore.so" "libicuuc.so.56" "libhpr.so"
        "libQt5Network.so.5" "libQt5XcbQpa.so.5" "libX11.so.6" "libiconv.so"
        "libiconv.so.2.2.0" "libSystemTransform.so" "libBase.so" "libcurl.so"
        "libssl.so.1.1" "libGLdispatch.so.0" "libGL.so.1" "libQt5DBus.so.5"
        "libhcnetsdk.so" "libStreamTransClient.so" "libQt5PrintSupport.so.5"
        "libQt5Svg.so.5" "libanalyzedata.so" "libQt5Xml.so.5"
        "libboost_thread.so.1.86.0" "libnghttp2.so" "libz.so" "libXext.so.6"
        "libGLX.so.0" "libAudioRender.so" "libQt5Concurrent.so.5" "libXdmcp.so.6"
        "libboost_system.so.1.86.0" "libXau.so.6" "libSuperRender.so.1"
        "libSuperRender.so" "libHXVA.so" "libHXVA.so.1" "libColorSpace.so"
        "libopenal.so.1" "libapr-1.so" "libaprutil-1.so" "libMultimediaComm.so"
    )
    _link_from_client "${client_dir}" "${player_dir}" "${player_files[@]}"

    ln -sf libaprutil-1.so "${player_dir}/libaprutil-1.so.0"
    ln -sf liblog4cxx.so "${player_dir}/liblog4cxx.so.10"
    ln -sf libapr-1.so "${player_dir}/libapr-1.so.0"
    ln -sf libiconv.so "${player_dir}/libiconv.so.2"
    ln -sf libcurl.so "${player_dir}/libcurl.so.4"
    ln -sf libnghttp2.so "${player_dir}/libnghttp2.so.14"
    ln -sf libz.so "${player_dir}/libz.so.1"

    # Drop upstream developer helper scripts and unused empty plugin directories
    rm -f "${server_dir}/translations/"*.py
    find "${install_dir}" -type f \( -name 'changeplatforms.sh' -o -name 'changeplugins.sh' \) -delete
    rmdir --ignore-fail-on-non-empty \
        "${player_dir}/playlistformats" \
        "${player_dir}/plugins/audio"

    # Strip insecure CWD-relative and build-machine RPATH/RUNPATH entries
    # while preserving/normalizing $ORIGIN paths needed for bundled libraries.
    # Runs after binpatch.py (prepare) so fixed file offsets are unaffected.
    python "${srcdir}/sanitize-rpath.py" "${install_dir}"

    # Normalize permissions: keep binaries/libs non-world-writable (0755) and assets 0644
    find "${install_dir}" -type d -exec chmod 0755 {} +
    find "${install_dir}" -type f -exec chmod 0644 {} +
    find "${install_dir}" -type f \( -name '*.so' -o -name '*.so.*' -o -name '*.sh' \) -exec chmod 0755 {} +
    chmod 0755 \
        "${client_dir}/AutoRestart" \
        "${client_dir}/RemoteConfiguration" \
        "${client_dir}/iVMS-4200.Framework-C" \
        "${client_dir}/iVMS-4200.AlarmCenter.C/iVMS-4200.AlarmCenter.C" \
        "${client_dir}/iVMS-4200.DeviceManagement.C/iVMS-4200.DeviceManagement.C" \
        "${client_dir}/iVMS-4200.Video.C/iVMS-4200.Video.C" \
        "${client_dir}/UpgradeClient/UpgradeClient" \
        "${player_dir}/Player" \
        "${server_dir}/WatchDog" \
        "${server_dir}/iVMS-4200.Framework.S" \
        "${server_dir}/iVMS-4200.AlarmCenter.S/iVMS-4200.AlarmCenter.S" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/iVMS-4200.DeviceManagement.S"

    # Keep all ELF directories and static manifests strictly read-only (0755/0644).
    # Runtime-only directories (UserData, Client/SDKLOG, Server/SDKLOG) are created
    # by tmpfiles.d, and write access to packaged non-ELF data subdirs/configs is
    # granted to the 'ivms-4200' group via POSIX ACLs in tmpfiles.d.
    # Package them as root:root 0775/0664 so st_mode matches the ACL mask on upgrade.
    find "${install_dir}" -type d -name 'maintain' -exec chmod 0775 {} +
    chmod 0775 \
        "${client_dir}/iVMS-4200.Video.C/WidgetLayout" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/Package" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/Reflect"
    chmod 0664 \
        "${player_dir}/Setup.xml" \
        "${client_dir}/iVMS-4200.Video.C/WidgetLayout/CustomWidgetLayout.xml" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/CloudP2PSetup.xml" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/Package/Package.xml" \
        "${server_dir}/iVMS-4200.DeviceManagement.S/Reflect/ReflectTable.xml"

    # Dedicated group and tmpfiles ACL rules
    install -Dm644 "${srcdir}/ivms-4200.sysusers" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    install -Dm644 "${srcdir}/ivms-4200.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"

    # Launcher wrapper, desktop entry, and icon
    install -Dm755 "${srcdir}/ivms-4200.sh" "${pkgdir}/usr/bin/ivms-4200"
    install -Dm644 "${srcdir}/ivms-4200.desktop" "${pkgdir}/usr/share/applications/ivms-4200.desktop"
    install -Dm644 \
        "${extract_dir}/usr/share/icons/hicolor/256x256/apps/4200.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/ivms-4200.png"

    # License files
    install -Dm644 \
        "${client_dir}/SoftwareUserLicenseAgreement.pdf" \
        "${pkgdir}/usr/share/licenses/${pkgname}/SoftwareUserLicenseAgreement.pdf"
    install -Dm644 \
        "${client_dir}/Open Source Software Licenses/Open Source Software Licenses.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/Open Source Software Licenses.txt"
}
