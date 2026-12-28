/* Starts LorexCloud.exe with joinleaf.dll loaded; without it, only device search is lost. */
#include <windows.h>

void start(void)
{
    static const char dll[] = "C:\\LorexCloud\\joinleaf.dll";
    char cmd[] = "C:\\LorexCloud\\LorexCloud.exe";
    STARTUPINFOA si = { sizeof(si) };
    PROCESS_INFORMATION pi;
    HANDLE thread;
    DWORD code = 1;
    void *mem;

    if (!CreateProcessA(cmd, cmd, NULL, NULL, FALSE, CREATE_SUSPENDED, NULL, NULL, &si, &pi))
        ExitProcess(1);

    if ((mem = VirtualAllocEx(pi.hProcess, NULL, sizeof(dll), MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE)) &&
        WriteProcessMemory(pi.hProcess, mem, dll, sizeof(dll), NULL) &&
        (thread = CreateRemoteThread(pi.hProcess, NULL, 0, (LPTHREAD_START_ROUTINE)LoadLibraryA, mem, 0, NULL)))
        WaitForSingleObject(thread, 30000);

    ResumeThread(pi.hThread);
    WaitForSingleObject(pi.hProcess, INFINITE);
    GetExitCodeProcess(pi.hProcess, &code);
    ExitProcess(code);
}
