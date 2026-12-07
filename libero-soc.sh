# Libero SoC environment (installed by the libero-soc package)
export LIBERO_ROOT="@PREFIX@"
case ":$PATH:" in
  *":@PREFIX@/Libero_SoC/Designer/bin:"*) ;;
  *) export PATH="@PREFIX@/Libero_SoC/Designer/bin:@PREFIX@/Libero_SoC/Synplify_Pro/bin:@PREFIX@/Program_Debug/bin:$PATH" ;;
esac
# License served by the local lmgrd (libero-lmgrd.service).  Override in ~/.profile for a remote
# license server (port@host).
: "${LM_LICENSE_FILE:=1702@localhost}"
: "${SNPSLMD_LICENSE_FILE:=1702@localhost}"
export LM_LICENSE_FILE SNPSLMD_LICENSE_FILE
