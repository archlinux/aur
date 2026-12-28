/* Wine's WSAJoinLeaf is a stub, which breaks Lorex's device search.
 * Loaded into LorexCloud.exe, this points dhnetsdk.dll at a working version.
 * Drop it once Wine has https://gitlab.winehq.org/wine/wine/-/merge_requests/11819 */
#include <winsock2.h>
#include <ws2tcpip.h>
#include <windows.h>

static SOCKET WINAPI join_leaf(SOCKET s, const struct sockaddr *addr, int len, WSABUF *caller,
                               WSABUF *callee, QOS *sqos, QOS *gqos, DWORD flags)
{
    struct sockaddr_in local;
    struct ip_mreq mreq;
    int local_len = sizeof(local);
    SOCKET ret = WSAJoinLeaf(s, addr, len, caller, callee, sqos, gqos, flags);

    if (ret != INVALID_SOCKET || !addr || len < (int)sizeof(local) || addr->sa_family != AF_INET)
        return ret;

    mreq.imr_multiaddr = ((const struct sockaddr_in *)addr)->sin_addr;
    mreq.imr_interface.s_addr = INADDR_ANY;
    if (!getsockname(s, (struct sockaddr *)&local, &local_len))
        mreq.imr_interface = local.sin_addr;
    return setsockopt(s, IPPROTO_IP, IP_ADD_MEMBERSHIP, (char *)&mreq, sizeof(mreq)) ? INVALID_SOCKET : s;
}

static void patch_import(char *base, const char *dll, const char *name, void *func)
{
    IMAGE_NT_HEADERS *nt = (void *)(base + ((IMAGE_DOS_HEADER *)base)->e_lfanew);
    IMAGE_IMPORT_DESCRIPTOR *imp = (void *)(base +
        nt->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_IMPORT].VirtualAddress);

    for (; imp->Name; imp++)
    {
        IMAGE_THUNK_DATA *names = (void *)(base + imp->OriginalFirstThunk);
        IMAGE_THUNK_DATA *funcs = (void *)(base + imp->FirstThunk);

        if (!imp->OriginalFirstThunk || lstrcmpiA(base + imp->Name, dll)) continue;
        for (; names->u1.AddressOfData; names++, funcs++)
        {
            DWORD prot;

            if (IMAGE_SNAP_BY_ORDINAL(names->u1.Ordinal)) continue;
            if (lstrcmpA((char *)((IMAGE_IMPORT_BY_NAME *)(base + names->u1.AddressOfData))->Name, name)) continue;
            if (!VirtualProtect(funcs, sizeof(*funcs), PAGE_READWRITE, &prot)) return;
            funcs->u1.Function = (ULONG_PTR)func;
            VirtualProtect(funcs, sizeof(*funcs), prot, &prot);
        }
    }
}

BOOL WINAPI DllMain(HINSTANCE inst, DWORD reason, void *reserved)
{
    HMODULE sdk;

    if (reason == DLL_PROCESS_ATTACH && (sdk = GetModuleHandleA("dhnetsdk.dll")))
        patch_import((char *)sdk, "ws2_32.dll", "WSAJoinLeaf", join_leaf);
    return TRUE;
}
