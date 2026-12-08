# Maintainer: Dudemanguy <dudemanguy@artixlinux.org>
# Contributor: Luna Jernberg <droidbittin@gmail.com>
# Contributor: Jonathon Fernyhough <jonathon+m2x+dev>
# Contributor: Figue <ffigue@gmail.com>
# Contributor: Dct Mei <dctxmei@yandex.com>
# Contributor: Felix Golatofski <contact@xdfr.de>
# Contributor: Jan Alexander Steffens (heftig) <heftig@archlinux.org>
# Contributor: Ionut Biru <ibiru@archlinux.org>
# Contributor: Jakub Schmidtke <sjakub@gmail.com>

pkgbase=firefox-esr
pkgname=(firefox-esr)
pkgver=153.9.0
pkgrel=1
pkgdesc="Standalone web browser from mozilla.org, Extended Support Release"
arch=(x86_64)
license=(MPL-2.0)
url="https://www.mozilla.org/en-US/firefox/enterprise/"
depends=(
  alsa-lib
  at-spi2-core
  bash
  cairo
  dbus
  ffmpeg
  fontconfig
  freetype2
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libgcc
  libpulse
  libstdc++
  libx11
  libxcb
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxrandr
  libxss
  libxt
  mime-types
  nspr
  nss
  pango
  ttf-font
)
makedepends=(
  cbindgen
  clang
  diffutils
  dump_syms
  imake
  jack
  lld
  llvm
  mesa
  nasm
  nodejs
  python
  rust
  unzip
  wasi-compiler-rt
  wasi-libc
  wasi-libc++
  wasi-libc++abi
  xorg-server-xvfb
  yasm
  zip
)
optdepends=(
  'hunspell-en_US: Spell checking, American English'
  'libnotify: Notification integration'
  'networkmanager: Location detection via available WiFi networks'
  'speech-dispatcher: Text-to-Speech'
  'xdg-desktop-portal: Screensharing with Wayland'
)
options=(
  !debug
  !emptydirs
  !lto
  !makeflags
)
source=(
  https://archive.mozilla.org/pub/firefox/releases/${pkgver}esr/source/firefox-${pkgver}esr.source.tar.xz{,.asc}
  $pkgname.desktop
  identity-icons-brand.svg
  # Make different channels installable in parallel
  0001-Install-under-remoting-name.patch
)
validpgpkeys=(
  # Mozilla Software Releases <release@mozilla.com>
  # https://blog.mozilla.org/security/2023/05/11/updated-gpg-key-for-signing-firefox-releases/
  14F26682D0916CDD81E37B6D61B7B526D98F0353
)

# Google API keys (see http://www.chromium.org/developers/how-tos/api-keys)
# Note: These are for Arch Linux use ONLY. For your own distribution, please
# get your own set of keys. Feel free to contact foutrelis@archlinux.org for
# more information.
_google_api_key=AIzaSyDwr302FpOSkGRpLlUpPThNTDPbXcIn_FM

prepare() {
  mkdir -p mozbuild
  cd firefox-$pkgver

  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    src="${src%.zst}"
    [[ $src = *.patch ]] || continue
    echo "Applying patch $src..."
    patch -Np1 < "../$src"
  done

  echo "${noextract[@]}"

  echo -n "$_google_api_key" >google-api-key

  cat >../mozconfig <<END
ac_add_options --enable-application=browser
mk_add_options MOZ_OBJDIR=${PWD@Q}/obj

ac_add_options --prefix=/usr
ac_add_options --enable-release
ac_add_options --enable-hardening
ac_add_options --enable-optimize
ac_add_options --enable-rust-simd
ac_add_options --enable-linker=lld
ac_add_options --disable-bootstrap
ac_add_options --with-wasi-sysroot=/usr/share/wasi-sysroot

# Branding
ac_add_options --enable-official-branding
ac_add_options --enable-update-channel=esr
ac_add_options --with-distribution-id=org.archlinux
ac_add_options --with-unsigned-addon-scopes=app,system
ac_add_options --allow-addon-sideload
ac_add_options --with-app-name=$pkgname
export MOZILLA_OFFICIAL=1
export MOZ_APP_REMOTINGNAME=$pkgname

# Keys
ac_add_options --with-google-location-service-api-keyfile=${PWD@Q}/google-api-key
ac_add_options --with-google-safebrowsing-api-keyfile=${PWD@Q}/google-api-key

# System libraries
ac_add_options --with-system-nspr
ac_add_options --with-system-nss

# Features
ac_add_options --enable-alsa
ac_add_options --enable-jack
ac_add_options --enable-crashreporter
ac_add_options --disable-updater
ac_add_options --disable-tests
END
}

build() {
  cd firefox-$pkgver

  export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=pip
  export MOZBUILD_STATE_PATH="$srcdir/mozbuild"
  export MOZ_BUILD_DATE="$(date -u${SOURCE_DATE_EPOCH:+d @$SOURCE_DATE_EPOCH} +%Y%m%d%H%M%S)"
  export MOZ_NOSPAM=1

  # malloc_usable_size is used in various parts of the codebase
  CFLAGS="${CFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"
  CXXFLAGS="${CXXFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"

  # Breaks compilation since https://bugzilla.mozilla.org/show_bug.cgi?id=1896066
  CFLAGS="${CFLAGS/-fexceptions/}"
  CXXFLAGS="${CXXFLAGS/-fexceptions/}"

  # LTO needs more open files
  ulimit -n 4096

  # Do 3-tier PGO
  echo "Building instrumented browser..."
  cat >.mozconfig ../mozconfig - <<END
ac_add_options --enable-profile-generate=cross
END
  ./mach build --priority normal

  echo "Profiling instrumented browser..."
  ./mach package
  LLVM_PROFDATA=llvm-profdata \
    JARLOG_FILE="$PWD/jarlog" \
    xvfb-run -s "-screen 0 1920x1080x24 -nolisten local" \
    ./mach python build/pgo/profileserver.py

  stat -c "Profile data found (%s bytes)" merged.profdata
  test -s merged.profdata

  stat -c "Jar log found (%s bytes)" jarlog
  test -s jarlog

  echo "Removing instrumented browser..."
  ./mach clobber objdir

  echo "Building optimized browser..."
  cat >.mozconfig ../mozconfig - <<END
ac_add_options --enable-lto=cross
ac_add_options --enable-profile-use=cross
ac_add_options --with-pgo-profile-path=${PWD@Q}/merged.profdata
ac_add_options --with-pgo-jarlog=${PWD@Q}/jarlog
END
  ./mach build --priority normal

  echo "Building symbol archive..."
  ./mach buildsymbols
}

package_firefox-esr() {
  cd firefox-$pkgver
  DESTDIR="$pkgdir" ./mach install

  local appdir="$pkgdir/usr/lib/$pkgname"
  touch "$appdir/is-packaged-app"

  install -Dvm644 /dev/stdin "$appdir/browser/defaults/preferences/vendor.js" <<END
// Use LANG environment variable to choose locale
pref("intl.locale.requested", "");

// Use system-provided dictionaries
pref("spellchecker.dictionary_path", "/usr/share/hunspell");

// Disable default browser checking.
pref("browser.shell.checkDefaultBrowser", false);

// Don't disable extensions in the application directory
pref("extensions.autoDisableScopes", 11);

// Enable GNOME Shell search provider
pref("browser.gnome-search-provider.enabled", true);
END

  install -Dvm644 /dev/stdin "$appdir/distribution/distribution.ini" <<END
[Global]
id=archlinux
version=1.0
about=Mozilla Firefox ESR for Arch Linux

[Preferences]
app.distributor=archlinux
app.distributor.channel=$pkgname
app.partner.archlinux=archlinux
END

  local i theme=official
  for i in 16 22 24 32 48 64 128 256; do
    install -Dvm644 browser/branding/$theme/default$i.png \
      "$pkgdir/usr/share/icons/hicolor/${i}x${i}/apps/$pkgname.png"
  done
  install -Dvm644 browser/branding/$theme/content/about-logo.png \
    "$pkgdir/usr/share/icons/hicolor/192x192/apps/$pkgname.png"
  install -Dvm644 browser/branding/$theme/content/about-logo@2x.png \
    "$pkgdir/usr/share/icons/hicolor/384x384/apps/$pkgname.png"
  install -Dvm644 browser/branding/$theme/content/about-logo.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dvm644 ../identity-icons-brand.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/$pkgname-symbolic.svg"

  install -Dvm644 ../$pkgname.desktop \
    "$pkgdir/usr/share/applications/$pkgname.desktop"

  # Install a wrapper to avoid confusion about binary path
  install -Dvm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<END
#!/bin/sh
exec /usr/lib/$pkgname/firefox-esr "\$@"
END

  # Replace duplicate binary with wrapper
  # https://bugzilla.mozilla.org/show_bug.cgi?id=658850
  ln -srfv "$pkgdir/usr/bin/$pkgname" "$pkgdir/usr/lib/$pkgname/firefox-bin"

  # Use system certificates
  if [[ -e $appdir/libnss3.so ]]; then
    ln -sfv ../libnssckbi.so -t "$appdir"
  fi

  # Register GNOME search provider
  install -Dvm644 /dev/stdin "$pkgdir/usr/share/gnome-shell/search-providers/$pkgname.search-provider.ini" <<END
[Shell Search Provider]
DesktopId=$pkgname.desktop
BusName=org.mozilla.${pkgname//-/_}.SearchProvider
ObjectPath=/org/mozilla/${pkgname//-/_}/SearchProvider
Version=2
END
}

_package_i18n() {
  pkgdesc="$2 language pack for Firefox ESR"
  depends=("firefox-esr>=$pkgver")
  install -Dm644 firefox-esr-i18n-$pkgver-$1.xpi \
    "$pkgdir/usr/lib/firefox-esr/extensions/langpack-$1@firefox.mozilla.org.xpi"
}

_languages=(
  'ach    "Acholi"'
  'af     "Afrikaans"'
  'an     "Aragonese"'
  'ar     "Arabic"'
  'ast    "Asturian"'
  'az     "Azerbaijani"'
  'be     "Belarusian"'
  'bg     "Bulgarian"'
  'bn     "Bengali"'
  'br     "Breton"'
  'bs     "Bosnian"'
  'ca-valencia "Catalan (Valencian)"'
  'ca     "Catalan"'
  'cak    "Maya Kaqchikel"'
  'cs     "Czech"'
  'cy     "Welsh"'
  'da     "Danish"'
  'de     "German"'
  'dsb    "Lower Sorbian"'
  'el     "Greek"'
  'en-CA  "English (Canadian)"'
  'en-GB  "English (British)"'
  'en-US  "English (US)"'
  'eo     "Esperanto"'
  'es-AR  "Spanish (Argentina)"'
  'es-CL  "Spanish (Chile)"'
  'es-ES  "Spanish (Spain)"'
  'es-MX  "Spanish (Mexico)"'
  'et     "Estonian"'
  'eu     "Basque"'
  'fa     "Persian"'
  'ff     "Fulah"'
  'fi     "Finnish"'
  'fr     "French"'
  'fy-NL  "Frisian"'
  'ga-IE  "Irish"'
  'gd     "Gaelic (Scotland)"'
  'gl     "Galician"'
  'gn     "Guarani"'
  'gu-IN  "Gujarati (India)"'
  'he     "Hebrew"'
  'hi-IN  "Hindi (India)"'
  'hr     "Croatian"'
  'hsb    "Upper Sorbian"'
  'hu     "Hungarian"'
  'hy-AM  "Armenian"'
  'ia     "Interlingua"'
  'id     "Indonesian"'
  'is     "Icelandic"'
  'it     "Italian"'
  'ja     "Japanese"'
  'ka     "Georgian"'
  'kab    "Kabyle"'
  'kk     "Kazakh"'
  'km     "Khmer"'
  'kn     "Kannada"'
  'ko     "Korean"'
  'lij    "Ligurian"'
  'lt     "Lithuanian"'
  'lv     "Latvian"'
  'mk     "Macedonian"'
  'mr     "Marathi"'
  'ms     "Malay"'
  'my     "Burmese"'
  'nb-NO  "Norwegian (Bokmål)"'
  'ne-NP  "Nepali"'
  'nl     "Dutch"'
  'nn-NO  "Norwegian (Nynorsk)"'
  'oc     "Occitan"'
  'pa-IN  "Punjabi (India)"'
  'pl     "Polish"'
  'pt-BR  "Portuguese (Brazilian)"'
  'pt-PT  "Portuguese (Portugal)"'
  'rm     "Romansh"'
  'ro     "Romanian"'
  'ru     "Russian"'
  'si     "Sinhala"'
  'sk     "Slovak"'
  'sl     "Slovenian"'
  'son    "Songhai"'
  'sq     "Albanian"'
  'sr     "Serbian"'
  'sv-SE  "Swedish"'
  'ta     "Tamil"'
  'te     "Telugu"'
  'th     "Thai"'
  'tl     "Tagalog"'
  'tr     "Turkish"'
  'trs    "Chicahuaxtla Triqui"'
  'uk     "Ukrainian"'
  'ur     "Urdu"'
  'uz     "Uzbek"'
  'vi     "Vietnamese"'
  'xh     "Xhosa"'
  'zh-CN  "Chinese (Simplified)"'
  'zh-TW  "Chinese (Traditional)"'
)
_url=https://archive.mozilla.org/pub/mozilla.org/firefox/releases/${pkgver}esr/linux-x86_64/xpi

for _lang in "${_languages[@]}"; do
  _locale=${_lang%% *}
  _pkgname=firefox-esr-i18n-${_locale,,}

  pkgname+=($_pkgname)
  source+=("firefox-esr-i18n-$pkgver-$_locale.xpi::$_url/$_locale.xpi")
  eval "package_$_pkgname() {
    _package_i18n $_lang
  }"
done

# Don't extract languages
noextract=()
for _src in "${source[@]%%::*}"; do
    case "$_src" in
      *.xpi) noextract+=("$_src") ;;
    esac
done

sha512sums=('fbb4216481440e9c3ba390c3ca1522d751dfafade5e7c3befcf61a569fe0c7b7563b65d7cb94d817f88b781bc08d7b891d1ffba6f562beee083897c9c5317a23'
            'SKIP'
            '4b53ee133a4ecaf068e240f6a05a1ebf4b788d67fe9141cc5b3561e1128907c8c3edb49bf2b24ba89daf1552f94ac48adf682dbe7dd070cffe7f78d98f2b3338'
            'b579b73176c72a5ecf36e3f63bba08fdb8041ae99d54e5cab906660fed6a9cf2311f7ca1ec1649e451cc6d5a4b1e6060b974b1d7befe9c8df3c5a89c50383c17'
            '2b06a2398e862fa4e61ee5e41971930a9c50a90fad4ee99231fa9f8d94d07e3f31a044d2a306a73e28367f654ad5568bf4a64ea42898a5001969022e3bc8e992'
            '83dc2f4da803d1354373aa4de252aa1ce3e3e0f4904d68475dd3873c2998e256c9351d0c390772f591885d27f963cf57200f096e02cbd13329b34f56e835177d'
            '53ee5b44c8d6f8501345fa5373301e5f373cd18bfb4cb0d1ab22568bb5743a2487e23bc313c5cb6b2943c6f36df8c7213e0d7632f463caaa23f6c287f90f80e4'
            '16e4462c6803bc635c8d43e9ae1894a376af3650edbef9bb499a4e13b82260fc70ed17069256807b5910d4d2bbffd74f6b8b5d10e0f80d84290b57d2272e090f'
            'ee4d393fe56098987157c9f6d65e9e9187d14e274b29589f41e15b52043fbccb7960058c1f75332c50ff7342d71a46e81d3141a45db34961763927ba3eb0b15c'
            '77eaead837b298e104cde55efa68da5b7d3e3f7f3c3c69ea57cbb48d14f1171ef540b0676045c61e60728e93a4aa12e8d108d9333a16d7cf0993427f9b611ae2'
            '828a0b2114e76d2ea2eba4937e155d58777b4da429375e3875125dc6df7cea6bcc767c577c4a5439a6ef3bc20162f8113673bf5214ed413dc48ea97f1adbb0f0'
            'c5c85ec63a7f06f41f7600aed477b327071637548f1749c821ef479ef685892af32f63af0511fc406e811a343298a02d3e146282db32d4798ab8fec18e7c27f7'
            '741140241007a5529b4ac3dbedaf56886293a180ba57d173ec90f3d156c1303ef62dddee700ad62853c3b4623b6a0c1256b031c5905317d06e4e791530f310bd'
            '72917beb8822518c663ea01d23ae18cb960abc7a9836ce4ccb5a1b9acfc304e962d2ed62b933b32ab04955543c083214c457711d4a0a66e168c63e16853343b0'
            '5ea96683c6d6ef7d96a6b79606e15808c09a891928f4401dd445e2c13e105c91e479688bd0deaf443ab7236badcd5bce0a3857ea3e00c793a6ca03fd2944a812'
            'a3dda01d5b7a46c179540a7d1734e1ee0455b4c504a1c8a6d5a0fcd580cc248f36147e559771cb08aa470352d38909375f5832ad921c9d632258364b89ad0bd5'
            '75644b612ac5cecfe8d615aea80304ebf39455f7d980bdc227715310189ff95b39ce09d56a02fea9de73daee030f1efbbeb9d909d90b665dc55d6cb8ee491fdc'
            'a48f3b7122c37ff0f40e50e5df6d3fda5ca0897aef1a67f3e316e35020ef75f5389fc6e61c915569251aed3bd083be4024c3bbc1954051900b542f6ba38763a4'
            'd4c9e5f70b590e972e3e3f5addeaec32c6377089b7a875a07e6cc739d360ab479cd94e3e6fb6cc77389ade4210685791e6f2b21f1a7f922294e61ca4e8568174'
            '4fe24867db7b57254e2a8f5a6322e45dc4604673a0fe255fff5ce069d651cde0ff49439fb8616e4291bc1c7fd0381b79f49ee1afe77007d4a4fbc25cda1864f7'
            '2e1cb5a3aaf108bcd89c5f3363d6dd3df1755c7da9981a665f426ce318e68227212bcd5faf61a8b279b170dcd47d2fa358a7a35ac667733af18880f05ea768d6'
            '12e8d1f0e0a91bf6c6fe840a307f6642821e7c9fbec1e98ea892b3af5338b5cc8e51f0973b76c5526e730c7087c27edb9b3153e16931b2ed73f8c2287f041a58'
            'a68bf8d375d4c5f9ae09dbd438e3fb0ec33e4ba6de701fe197920b4aba2490536cc341a69a6e862a2399a45ff9ad4cbdff19ee270f20fc362dbac9c3c0db7e91'
            '7766048e508fbf67c4edeff2d21b3d8ebce861ce01b0673874690b7696a4f079fe7fe2f95115452ffbc3add4290fbd9b98999e81a0ce1d451d0a388765255e3a'
            'e674236a817ba0ec071b7f1de95cacb156f6f80806157d3524562330a852b332551ee36daed8a5da93f1442eef31a63142797e5955d525408904b947a1a6697a'
            'a562fbdb4ad6bee117a0e4a6f3c58d067ab0a7a7f54df0d1158739e8521b50598a687482748a14929d180b16605b8f9a15f1a54fd753aca9fd1626ee78169234'
            '7d0993fb8c56d4c6d0348b60bfaed5c8452f1f442ec3e3751940f05c8177e8cd8289dc47488b4d61eb686266fbff6fb3962ae9e685f7ca71d8eb665e81256d5b'
            '2bc453bec12a78bda8be738978479ad9f6bb3a1de697bcc7065e6b287d66a71c51daf6faff9d095fa9131c858d11d7ef3be38dd8f3df90b51ed54058172ad509'
            'dfa18a286abb8fcf398e830438e3cca7ff5a22a384c49c8b9013ff97226158fd8fdbce1b0f09a1ed8494d7727ee6547c8b961c55ec1736774304badf9c91e383'
            '5bf47f2c8aa1fe6ac215dc414d16a53bc1277303f5827ac7cb5459e6b07852c7cad5d9ffc532c38e3382be80eaa50ee597f8aa9b799f302495d8d32b0733ff7d'
            'a86a93438290db00f31b295f60108111a34c71c77f8fdfc1255af575322dc45187b0871d6f6f8499cd4550dab682fddbc145f2efc060af49f161b94c4154e5e5'
            '3b3f00c0cd7c5f70af0d02c0f9db06a0bd4de72c527b4a3a419496d7ad1e7d954bf6b037394284740ef641cc960da0dccb7b60cbe66d16ed381f121ab8f6196c'
            '5ca1eadc01111aab93a55292eb5900e54f8038bb5509da58b42da438daf96bc4c23a1b03ffec09cd0d0cbad074bc2b4d4c5cf1668f6866518d2d26725a23eefe'
            '3ffd14e14adeeffe063a096df3a567394b5cfb37e3eab047656aa55ca56af55efd245a1970547e8adbe5896da6b635db63004cce126efd457d0746482e312c7a'
            '2f1493a9bcb04e30ec0918d9a9e4f5a9a670ac47414b3954e890111c871836ce5a383766effaba629a4209bdbb37de2f1a070894212d5a331ad8bde4938b1b07'
            '24650177e5e1db66d2e4173450c30afd242e3ddb0ebb2fe913791c6b6e518e481576a276a3e693fde8cfc861061e2674797ed9d3990acca33d45213cf5ce10dc'
            '8e56ad1063b1d2a2a2d36e9104778c7d6c4cf7d55b971bd966720b4e6aa0cda8d91561f08ccec36d91aa7f95aa0d895400099686289007248ccc7d2d1f00d6ae'
            'c1e0255e3000ceefa97372394f848a9e7b13ce53736cd4282a9c4a4a166650d5e29a477f423250d04afa0abefb3199323e75b60c9261cc55bf96dbb0af53d1d6'
            'b9e8c39ebb07f62b5806df36f3f30880f0d2195cbcf277a8f83db22f8ed98790a062b9108366b39032a64468f90517d10282e357066d3e422c56cde50859e794'
            '8ebf4eb5b292504952ca30a583c8c83457fbba788a10dd2b4df44678f141e1b2ef79b2c7066c01bd6cc8f029c8ed61ee9b3ab618e1f3bcaf7ebe2b4bd916c028'
            '66ffdf2bfabe3274baa7e174784434288a567d8343cdb8262caf51abe145ea9ae84daf6d207110c56a4ccdb4609089d8d8ceaa8372997baa3a84cf88ae4ea519'
            'd84aba67c0a82bfe746ac12d83954263e6e3b0adb0c35c1579ba9191b1b362186c214fedea362704c594772c029d34edd4cce00ea80353450b7732f395465ea2'
            '2fe2520e8adcf1799d5ec8e07b939eae4a340d6c9e0f0d0680fe35ae97528980cdcde412f3d155aafe5a2e01b89e90bcd4dd19322edece2c305cc4e29e89f0e2'
            'd983e6769e446bd16a3e536454cfdc47512b012ccbb1a280f5155ee08d48bae3d434462bc8f949c1f92da49cf154ff3bf4c1ef9b8a736b0f6a573e5a807dec38'
            '9266edf4cbc29a166a5509615ae05d2f8cbfae6d66138cba91876ba6524de5c4834dae0d843d589693ff3ffd0a0f38da52de22f718b1356b5a1c049ad4a15286'
            '711c4bfa07b01c5853138cce5a3327af046d60731c718fd872f53e4a638a99c66e0feb00d3fa59c10493bcc7c3595085778c1b7adf1bc344a20190079f916fd2'
            '7c2f3fb490c53d030cd19b44de62db8e710934fed9aa0c14090cc33268f77c6afd21bf55d449feb6c80086c233f6d04e2b2aaa2d5956ba6a8626eee8e0115bfc'
            '799d03e044d5e9f28bb03d686d95db051b28afd7586a010e5c103a81b85e97b1b2a2156fe1306f2d8473589e5fc546e686f8c5bfdf82da3c85b20e53731ba2be'
            'c713419c1f85bee54f65553994537eef79a4bf8c1b15a414b4241f32af98fe04bf42acdf35f97dc1c39d59c31d574e4a9037b2c7d2ed36926b9382d872714a53'
            '098761e6570a66ab76d7680b1d0b22f348272998f0b7ca9d47e8927bba99494e2a8a9e89d09a2bf289f53517af8dd2f8f6872a9f46ed8b056ab04013f375e3a1'
            '5d2668fe0326bb505e52d77d676fc9e41187938a13a3f3fbb55f8919036f565a42ff62f64f5e12ff69cdfcd36b131a8d3e621cc30c4355ccfa7ed4afa42f57fb'
            '6adaaadd97fd5dcadf581c493e3dab43ea7a670903ed4554679a3726b4a116531a8bf543b8a7e7b183cd4b13cd09bdbcf38868977be06684b270c75024f02e34'
            '9e7430f09f95d9ce2f1773ae893f52f4833d68c983b51417b336083d907463f73e7495d60a4571eb86dce3c80193b8e04d74ae9a0822901b604d5358a60f9b5e'
            '24c121be0bda05c5c13ce536850927f82c3e6e4bda0d0907d5cef1807e1f007900b5dcee15a06499ebf0e5d9e0a1adf26666ff9ad8b7c6c633c22fbf4f20a8e6'
            '9d2acb0aa5ba3d595453f4b4351cbec45e009cf8c5496434382f35a7e3cf13deb9cff275153d36bca3680441006978f862bc689b336ef623b31a471c0a509ed5'
            '15b60c455dacff0e0ed960e833229f1ced60bffb7a20c369b9381bd2ab4665298ba0bcd7f01295ec70fba44871f598e42c5dbe2d494e5fcaf01587756f193333'
            '4ec0638b1bc511ca27bd5a89c1373822a372e162643676aa2479c256de38dda300287f299ece2edc52c96f7dbb12986ffc0bc63a92e574d67fcc73d6e02d86c2'
            '4e88814f4f14d8f2b44d3551e5e7fc0474873797691fba609f07eb93ea4c6b7cdec79f247db76e24909a3b556d9fab26cdda6e38c5c5885c39214b515b3c063f'
            'eac4fa64cab786524ee904b90dc941815d362bbb4ebbbd4e3b4b7afa194fbe1bcf06a017c987ba408aa2ca303cc6c3b31374302526813a06cddb26745190e61b'
            'b2b8004fac12818da665eb9511408d7480665f575083281ab1b4d3121071f398966b22c27e8527f09dc21c4a0091e76e962d9df6eb35e525241bd4f756c76700'
            '827dc0f784caa7e4b52721b6a652ef23b4e8c4404d9071011afc7dcd6a494cc89684b8a78d0ac7d1e2c15352548a80e325515ef8094cf02db6a367c947384899'
            '4bfe8a1c634f6bbe390d03df2fc8ee1bd49f2fb2acd6268848d1ab99c3b33e14ead408eacf9c3ae0e4d40daf57d71b8c9b2cd1a81a31aa5d4875b95f87d76341'
            '73cfc456658889d478ae4f1096829a0f302f535693b57d902339e41248f764e5de6599b6c8c5e818da090b3924b77c178a3252ce376589478fb28cbf48ff841d'
            '9d78788725ee3c2cbb219ce2aec682c5a4e6f2767f07b324d22bf238ebb5d8476caf3b1c818ce21a26b5690872f45019da7dfec85c144ad30de6394f046a4c02'
            'e30b440227d9a457f936fc468289c1c68ec2b532913ce2c7e24eb2736af91cbd0a7e04e3c394b047850895d257146e7195805cb92a833c1f974dd008513af9a0'
            '696abf228a112d654c34b2b83f240489c5dfc729de94a898f4b9f5696a955f96ce006a4ccf99bc75cd8218af9ba86eda02d00d8e0a1c7eb2e70011d07b567e7c'
            '27083ddcff6b1f5ddec2519ff3c2c8e262f728de38dfd5fa341615004af61a6d038b181e48f01d2155f2c85111bac2e1528f63a6c88fc322ebd7589c8c47ee7d'
            'df4467b53c28908fb5bb75ea99b085e5363a4ed942494aa78d77b6b03458d75550b7cc541fe9dd585aaae009c16bc78a0e90903629f6d34423b3592ce9d9de00'
            '6134945ea1de2835fce4c820f124a50c0aaa97f8e950732d954f86f8e9979f8c622fa94e77b2a8f2b2161ad22e88313104f6425d1af76af4c12dd4dbc49ef451'
            'fe626f256da3865e027730c419fad6ede58d153db8d00ead29073073a916695891103c8d6a0e8a52aa564560fcebf50a1b614e8e9a96d6430b54496d1ad031be'
            'e50525cad35ad16a08166f7d6386f28e2490ec6fed1fee4f44127e48c587bda16334d910d1cdc7db68aa61585fdf9c4dc8d37fa9bb94fa37affdb96ca741818e'
            '2c51edb2e58790133a4771e2ac704cfc0632fa6686654d01420d2e63469afd37ef5cf655348339ac7bb775c6051493efda603125fe9a24439a52da20cec079a2'
            '81ee36e6ae2cb9d991ebe1bf13368bf038faf9b8f357f10ecb72ded14bace34862879226fb7ecf4883f37cbe10c1189753b9ae9b33874fe32042f3d3ef4a828d'
            '580c3f2cddf44ec17f3a0dae208ea777d7247c618f288eb6c747667f8fb6f0c1fe38c25b065a8d47b5e846062cf7b0a0ad6ed1aa52fa95735796e9778af39286'
            '0aa4f93e2f6c05ec4a6f6015e75ab6da85237b57bb6dda120014de4bd5da3646db9c58a07ff38ec057d559cca3665cd393b8c6114a2cbb24cda03eecc7c62ef1'
            'b6ffa02c103a41dbf3975b46a912275095c10a2ba3854ea55d3c8fa89c920e80e4c21638b5272a5ef7224e27c3b1c17ad9ea75fcb24bc74347022c9c3d2d0f5f'
            '961eac0a7880fbabd906299acf044651f4484832faf885bb135168d41b9d5ed48fb07334ef7d7b36b00d38f5c02155015973425300803eeee5bdaf1ce667780a'
            '53094e1411c75b71357f7fd8ea836bda90861ebeb01242ead6f64f92868083f32d79c7625f7281ed5d43f59e01b7880f18b5e49a117b04e965187343969678e0'
            '49b1214fa914683040cfab153623dd3b18bd8e451cdbc8116e4028edeb97d67b9e1d70b03446dd3d0e12087db535dd8bda7551eb561b66273cd67d99b710eb59'
            '930ed35126162e6175c07045bdce576b774203acbd71dcb93021a72f293611eb7d16226199b029831e6bbd0117573a37b9d263ff174b8a550788627823154860'
            '0b69fbb0fa9bc471a69f37358f5c01bb287f0a698762eb20feb817f52b6f0771cced668e40fb49ec2df2761023e0b9c874658e8a163a850bbfcb1310b73c4232'
            '98dd562a93f2ae6b00be68e40e5ac89d63afe0160d18e38b14b40cdbacb8d3c0c4cfb153afc498f5b1f408b078aceb73bba913fe319d06d50f25ef9d376e801d'
            '488fcdaac614a1405bdddc8cee98307c9839a8eb3ac371b56df42ae43b8f0d010eb2b93c4f5f3f44f14102d16c145460f06ee72960be5b8afc5c063a2d09a5ea'
            'b146ef75e1665f97656bc0b785fe55f747aca61ffe076e5a48f3857805783d4d7de57963f89b4405d91fb59daee6b02817eb829b41e7b2b13e221ad2942b4c37'
            'c2e4f01876596507111f6e9dd1f82a5022de3fbde9cbd09fd7dc88e68ed7c45d5a877c1b5f1bdd29b6bceef21e5a5e7a2b4b6d82a94da39b24a9fd0a28281991'
            'cf38a39df06d6c0dbe3f2d8491cfa4e31d5d01990e772f58e4c0ba3bcad2baa80f9d827f796a0f8f9ca6ae6eb0ae987fd1df84ffe25bac11ebe9194f1a528a19'
            '30880a8d28fbfe249bcbb2e8d40eeecba2979db2c5522fdb9b52f937001c2f1fee57951a31b637b54ae968a122d06c093fe7eb9ba9ced3dbca68640b3cdb9bca'
            '313c055aca5ec1ecc603dc985d654bfbf4f35f3ec1e0c02680903f1c9d92bb8d544b61c7edc142f59f00d16d599f6f33937bc0b04bcdfed1ae26846330036a7c'
            'a6ad66247c62dc38594410d8abfcd901a7158b23ea98338332715a615b80868989c19f0808256b7d704beeee02993f7c37629c76ac1da19c3e9b616e2fae52e3'
            'dde3a6f563dc3c341e0bea58d44c9016cc6d45f1e55a0e589a672259986cc5f0af7efade77e56cbc2cd69522e235eccf61f4e9c826e05b194c7feb0f283737cc'
            'a947d3884b0c5bdac71d15946ef196d193d72630df0e7dcc3fc39b958adbbfa168654b2a1ce95bacc74a1875b32a750ef8d8ae60bccd319c888a31359023030e'
            '6e70f2f787f40ae8a2f981a90a0d33d60780f2f83f7dd27ba15a60414906957b86e86ea4c13b78297fb65354193e21601424fb761ada528913a890885e332fc3'
            '72dfab6d2932f2c89972c5600d8cd54bef8e1ea90f2b735faf718258e3459c1bc0e7758b4e4d33d15a573f06784dba2ebfc3c44e7fc2d14cb8981f3cbd8d3060'
            'add71b6f60c1836f0e3c326b4e4d90ab45a4c315677a04ddefe21365139442d465b46be4b76de53e1123d97708e518f7a7ffea843c5fdc11b9f61d5729b1f441'
            '9fc7a035e0702e42fc9d521629b913e7e1857df7771fc7c46c161c2e2d3d15ce1afdf0e35a1837d9c892c0215ca56936e9dc2bbc4b8907e92d0caab74492634e'
            '8909bf2b54bc2eb851592c119425082f1dbcb7befbd6b43a71a488ae9ab09e8b748fd3e77ce944ababde5c5d79881c5246bd983e10014b2380006646551f2f94'
            '435f62186fdb68ef32b44c98c1240fcd15c8182ac795a57372ea76341359e0348455730d3bc16c4545eaca7c1611d49103bd18aa1ed02206db14a5f2b45bd4b2'
            'eb9a83dd5279a8801bb5b7907d33f53db4d781ab55375bccfb7344eb2a2994f5860182bb783b35fd0024cd9d23eac5e32d1f44ba560cdf3ff6f7021d12861200'
            'e8c88925999caf61dfffca056ce8dec7959175e682ab090d0b42ac35484093c0bfda3da373b33a23e99372cbc75280a47ff2747abf33385a81bdfb49525c52bc'
            '11ae75b49bdc661e72fd37933c9400daabe99b957ec1c28c5626a5a23f2d54101bb48973bf551f4c99517fcca7c1223bbec8c67aee05ab28989373296cd71bf2'
            '6019a2c805133fb497065f7a3804077e4d0c347c062ae0d1422a8be44978df1b29bcbb8d64ba5b864dba583b2d523c27ae6bd9e49fce8d5c1bf61f13c808e1c5')


# vim:set sw=2 et:
