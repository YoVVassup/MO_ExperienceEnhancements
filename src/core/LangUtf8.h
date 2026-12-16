/* LangUtf8.h - pure UTF-8 -> UTF-16 decoder (no game/engine deps). */
#pragma once

/* UTF-8 -> UTF-16. Leading BOM is consumed; bad bytes become U+FFFD.
 * Writes into [dst, end) and guarantees NUL termination. Returns the
 * (advanced) destination pointer. */
inline wchar_t* Lang_Utf8ToWide(wchar_t* dst, wchar_t* end,
                                const unsigned char* s)
{
    unsigned c, c2;
    if (s[0] == 0xEF && s[1] == 0xBB && s[2] == 0xBF) s += 3;
    while (*s)
    {
        if (*s < 0x80)                  c = *s++;
        else if ((*s & 0xE0) == 0xC0)   { c = *s++ & 0x1Fu; c = (c << 6) | (*s++ & 0x3Fu); }
        else if ((*s & 0xF0) == 0xE0)
        {
            c = *s++ & 0x0Fu;
            c = (c << 6) | (*s++ & 0x3Fu);
            c = (c << 6) | (*s++ & 0x3Fu);
        }
        else if ((*s & 0xF8) == 0xF0)
        {
            c  = *s++ & 0x07u;
            c2 = *s++ & 0x3Fu;
            c  = (c << 6) | c2;
            c  = (c << 6) | (*s++ & 0x3Fu);
            c2 = *s++ & 0x3Fu;
            c  = (c << 6) | c2;
            c -= 0x10000u;
            if (dst + 1 < end) *dst++ = (wchar_t)(0xD800u + ((c >> 10) & 0x3FFu));
            if (dst < end)    *dst++ = (wchar_t)(0xDC00u + (c & 0x3FFu));
            continue;
        }
        else { s++; c = 0xFFFDu; }
        if (dst >= end) break;
        *dst++ = (wchar_t)c;
    }
    if (dst < end) *dst = 0;
    else end[-1] = 0;
    return dst;
}
