#include <cassert>
#include <cstring>
#include <string>
#include "LangUtf8.h"

static std::wstring decode(const char* s, size_t cap = 64) {
    wchar_t buf[64];
    std::memset(buf, 0, sizeof(buf));
    Lang_Utf8ToWide(buf, buf + cap, reinterpret_cast<const unsigned char*>(s));
    return std::wstring(buf);
}

int main() {
    // ASCII
    assert(decode("hello") == L"hello");
    // BOM stripped
    assert(decode("\xEF\xBB\xBFhi") == L"hi");
    // 2-byte (Cyrillic)
    assert(decode("\xD0\x9F\xD1\x80\xD0\xB8") == L"\x041F\x0440\x0438");
    // 3-byte (Chinese)
    assert(decode("\xE4\xB8\xAD") == L"\x4E2D");
    // 4-byte (emoji -> surrogate pair)
    std::wstring r = decode("\xF0\x9F\x98\x80");
    assert(r.size() == 2);
    assert(r[0] == (wchar_t)0xD83D && r[1] == (wchar_t)0xDE00);
    // Bad byte -> replacement
    assert(decode("\x80") == L"\xFFFD");
    // Empty
    assert(decode("") == L"");
    // NUL termination on full buffer
    {
        wchar_t buf[4];
        const char* s = "abcde";
        Lang_Utf8ToWide(buf, buf + 4, reinterpret_cast<const unsigned char*>(s));
        assert(std::wcslen(buf) == 3);
    }
    return 0;
}