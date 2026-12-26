// Compatibility shim for CEF 60 / qcef 1.1.8.
//
// qcef's binary references the old global
//   std::ostream& operator<<(std::ostream&, const wchar_t*)
// symbol (_ZlsRSoPKw).  It used to be provided by libstdc++, but modern
// libstdc++ no longer exports it, so loading libqcef aborts with
// "undefined symbol: _ZlsRSoPKw" before main().  qcef only defines this
// operator in its test program (src/tests/web_demo.cpp), not in the library.
//
// A tiny preloaded library supplies the missing symbol for the client.  The
// operator is only used by CEF's wide-string logging/check paths, but the
// dynamic linker resolves it up front because qcef has a GLOB_DAT reference.
#include <codecvt>
#include <locale>
#include <ostream>
#include <string>

std::ostream& operator<<(std::ostream& out, const wchar_t* wstr) {
  if (!wstr)
    return out << "(null)";
  try {
    std::wstring_convert<std::codecvt_utf8<wchar_t>> conv;
    out << conv.to_bytes(wstr);
  } catch (...) {
    out << "?";
  }
  return out;
}
