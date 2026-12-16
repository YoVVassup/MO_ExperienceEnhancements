#include <cassert>
#include <cstring>
#include <string>
#include "AppendCStr.h"

int main() {
    char buf[16];
    std::memset(buf, 0, sizeof(buf));
    unsigned p = AppendCStr(buf, 0, "hi", sizeof(buf));
    assert(p == 2);
    assert(std::strcmp(buf, "hi") == 0);
    // append more
    p = AppendCStr(buf, p, " there", sizeof(buf));
    assert(std::strcmp(buf, "hi there") == 0);
    // clamp at cap-1, NUL terminated
    char small[4];
    std::memset(small, 0, sizeof(small));
    unsigned q = AppendCStr(small, 0, "abcdef", sizeof(small));
    assert(q == 3);
    assert(std::strcmp(small, "abc") == 0);
    // empty src
    char e[8];
    std::memset(e, 0, sizeof(e));
    unsigned r = AppendCStr(e, 0, "", sizeof(e));
    assert(r == 0);
    assert(e[0] == 0);
    // pos already at limit
    char t[4] = "ab";
    unsigned s = AppendCStr(t, 3, "x", sizeof(t));
    assert(s == 3);
    assert(t[3] == 0);
    return 0;
}