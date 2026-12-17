# Maintainer: nahdd123 <nahdd123@gmail.com>
pkgname=wps-office-kr-bin
pkgver=12.1.2.30327
pkgrel=2
pkgdesc='WPS Office Korean-patched build (prebuilt binary from GitHub Releases)'
arch=('x86_64')
url='https://github.com/nahdd123uosackr/wps-office-kr'
license=('LicenseRef-WPS-EULA')
depends=('fontconfig' 'xorg-mkfontscale' 'libxrender' 'desktop-file-utils'
         'shared-mime-info' 'xdg-utils' 'glu' 'sdl2' 'libpulse'
         'hicolor-icon-theme' 'libxss' 'sqlite' 'libtool' 'libxslt' 'libjpeg-turbo')
optdepends=('cups: printing support'
            'pango: complex (right-to-left) text support'
            'ttf-wps-fonts: Symbol fonts required by WPS Office'
            'ttf-ms-fonts: Microsoft fonts recommended for WPS Office')
provides=('wps-office-kr' 'wps-office' 'wps-office-mime' 'wps-office-fonts')
conflicts=('wps-office-kr' 'wps-office' 'wps-office-365' 'wps-office-cn'
           'wps-office-mime' 'wps-office-fonts' 'kingsoft-office')
options=('!strip' '!debug' '!emptydirs')
install=wps-office-kr-bin.install

_gh="https://github.com/nahdd123uosackr/wps-office-kr/releases/download/v${pkgver}"
_pkgs=(
  "wps-office-kr-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst"
  "wps-office-kr-mime-${pkgver}-${pkgrel}-any.pkg.tar.zst"
  "wps-office-kr-fonts-${pkgver}-${pkgrel}-any.pkg.tar.zst"
)

source=("${_pkgs[0]}::${_gh}/${_pkgs[0]}"
        "${_pkgs[1]}::${_gh}/${_pkgs[1]}"
        "${_pkgs[2]}::${_gh}/${_pkgs[2]}")
sha256sums=(
            'a55bf6d167eaee917c16564bd2f14d8ac6e6ec2129994fdf62c02962742c4af7'
            '76e7986266effee1c8f65803615cc1cc140c4474bd4e98662ba190f29f7f380a'
            'c3ca7f41a7c0e9072ff203f1fd2ce50800aea204dee5e75d101710a755aba00a')

package() {
  # 미리 빌드된 pacman 패키지들을 그대로 풀어 재패키징한다.
  # .PKGINFO/.BUILDINFO/.MTREE/.INSTALL 은 메타데이터이므로 제외.
  local p
  for p in "${_pkgs[@]}"; do
    bsdtar -xf "${srcdir}/${p}" -C "${pkgdir}" \
      --exclude='.PKGINFO' --exclude='.BUILDINFO' --exclude='.MTREE' --exclude='.INSTALL'
  done

  # 1. custom-wps-office.xml 제거 (표준 openxmlformats MIME 타입 덮어쓰기 방지)
  rm -f "${pkgdir}/usr/share/mime/packages/custom-wps-office.xml" 2>/dev/null || true

  # 2. wps-office-prometheus.desktop에 표준 MimeType 선언 주입 (KDE 압축 프로그램 폴백 방지)
  if [[ -f "${pkgdir}/usr/share/applications/wps-office-prometheus.desktop" ]]; then
    if ! grep -q "^MimeType=" "${pkgdir}/usr/share/applications/wps-office-prometheus.desktop"; then
      sed -i '/^Categories=/i MimeType=application/wps-office.et;application/wps-office.ett;application/wps-office.ets;application/wps-office.eto;application/wps-office.xls;application/wps-office.xlt;application/vnd.ms-excel;application/msexcel;application/x-msexcel;application/wps-office.xlsx;application/wps-office.xltx;application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;application/wps-office.doc;application/wps-office.docx;application/msword;application/vnd.openxmlformats-officedocument.wordprocessingml.document;application/wps-office.ppt;application/wps-office.pptx;application/vnd.ms-powerpoint;application/vnd.openxmlformats-officedocument.presentationml.presentation;' "${pkgdir}/usr/share/applications/wps-office-prometheus.desktop"
    fi
  fi

  # 3. wps-office-disable-mime-detection 실행 파일 보장
  if [[ ! -f "${pkgdir}/usr/bin/wps-office-disable-mime-detection" && -f "${pkgdir}/usr/lib/office6/wps-office-disable-mime-detection.sh" ]]; then
    install -Dm755 "${pkgdir}/usr/lib/office6/wps-office-disable-mime-detection.sh" "${pkgdir}/usr/bin/wps-office-disable-mime-detection"
  fi
}
