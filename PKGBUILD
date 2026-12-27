# Maintainer: AlphaJack <alphajack at tuta dot io>

_pkgbase="piper-voices"
pkgname="$_pkgbase-common"
pkgver=1.0.1
pkgrel=3
pkgdesc="Voices for Piper text to speech system (common files)"
url="https://huggingface.co/rhasspy/$_pkgbase"
license=("MIT")
arch=("any")
depends=("piper-tts" "alsa-utils")
optdepends=(
 "speech-dispatcher: tts support for third party apps"
 "$_pkgbase-minimal: single voice for en-us"
 "$_pkgbase: voices for all languages")
source=(
 "https://huggingface.co/rhasspy/$_pkgbase/resolve/main/voices.json"
 "piper-tts-generic.conf"
 "piper-dispatcher"
)
b2sums=('SKIP'
        '590aa70df0e54b75f561206b69ece1ba72eebef164afb2ac79cdf48b79bc8820ff6a3b24a375fbdf6b8cb344ce45ebe72e0f8d2fa08c29ace4591fad386265bb'
        '2dfdfe1d849ae26928754ec29a5f41036f91a11f9a51d201537bdfc61ff99ecd33c54b44120cb3feeeed28b5053b711e6111fc381f6182832b9909069fb138ce')
options=("!strip")
install="$pkgname.install"
backup=(etc/speech-dispatcher/modules/piper-tts-generic.conf)

package(){
 install -D -m 664 "$srcdir/voices.json" -t "$pkgdir/usr/share/$_pkgbase"
 install -D -m 664 "$srcdir/piper-tts-generic.conf" -t "$pkgdir/etc/speech-dispatcher/modules"
 install -D -m 775 "$srcdir/piper-dispatcher" -t "$pkgdir/usr/bin"
}
