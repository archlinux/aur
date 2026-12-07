# Libero SoC environment (installed by the libero-soc package)
export LIBERO_ROOT="@PREFIX@"
case ":$PATH:" in
  *":@PREFIX@/Libero/bin:"*) ;;
  *) export PATH="@PREFIX@/Libero/bin:@PREFIX@/Libero/bin64:@PREFIX@/SynplifyPro/bin:$PATH" ;;
esac
# License served by the local lmgrd (libero-lmgrd.service).  Override in ~/.profile if you use a
# remote license server (port@host).
: "${LM_LICENSE_FILE:=1702@localhost}"
: "${SNPSLMD_LICENSE_FILE:=1702@localhost}"
export LM_LICENSE_FILE SNPSLMD_LICENSE_FILE
