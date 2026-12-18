# -*- coding: utf-8 -*-
"""Варианты знака храма: SVG и страница logo.html"""

# Силуэт храма: четверик, четырёхскатная кровля, барабан, луковичная главка.
# Окна, дверь и круглое окно кровли вырезаны (fill-rule: evenodd).
CHURCH = (
    "M13 54V38L11 38L26.5 25H27.5V18.5H36.5V25H37.5L53 38H51V54Z"
    "M26.8 18.5C24.6 16.6 25 13.4 27.6 11.4C29.8 9.7 31.3 8.2 32 6.2C32.7 8.2 34.2 9.7 36.4 11.4C39 13.4 39.4 16.6 37.2 18.5Z"
    "M29.6 54V45.6A2.4 2.4 0 0 1 34.4 45.6V54Z"
    "M32 30.3A1.7 1.7 0 1 0 32 33.7A1.7 1.7 0 1 0 32 30.3Z"
    "M17.4 49.6V44.9A1.3 1.3 0 0 1 20 44.9V49.6ZM23 49.6V44.9A1.3 1.3 0 0 1 25.6 44.9V49.6Z"
    "M38.4 49.6V44.9A1.3 1.3 0 0 1 41 44.9V49.6ZM44 49.6V44.9A1.3 1.3 0 0 1 46.6 44.9V49.6Z"
)
CROSS = ('<path d="M32 1.2V6.3" stroke-width="1.7"/><path d="M29.1 2.9H34.9" stroke-width="1.45"/>'
         '<path d="M30 5.6L34 4.4" stroke-width="1.25"/>')


def _cross(color, scale=1):
    return f'<g fill="none" stroke="{color}" stroke-linecap="round" transform="scale({scale})">{CROSS}</g>'


def church(uid="", cls="", color="currentColor", sky=False):
    fill = f"url(#sky{uid})" if sky else color
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
            f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#1B2A4A"/><stop offset=".5" stop-color="#4F8BC7"/><stop offset="1" stop-color="#D9A441"/>'
            f'</linearGradient></defs><path fill-rule="evenodd" fill="{fill}" d="{CHURCH}"/>'
            f'<g fill="none" stroke="{color}" stroke-linecap="round">{CROSS}</g></svg>')


def okno(uid, cls=""):
    k = f"k{uid}"
    g = f"g{uid}"
    return (f'<svg class="{cls}" viewBox="0 0 64 76" aria-hidden="true" focusable="false">'
            f'<defs><clipPath id="{k}"><path d="M6 72V34A26 26 0 0 1 58 34V72Z"/></clipPath>'
            f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F6DB5"/>'
            '<stop offset="1" stop-color="#CFE3F3"/></linearGradient></defs>'
            f'<g clip-path="url(#{k})"><rect x="6" y="6" width="52" height="66" fill="url(#{g})"/>'
            '<rect x="6" y="65" width="52" height="7" fill="#D9A441"/>'
            '<g transform="translate(12.2 31.6) scale(.62)"><path fill-rule="evenodd" fill="#1B2A4A" d="' + CHURCH + '"/>'
            '<g fill="none" stroke="#1B2A4A" stroke-linecap="round">' + CROSS + '</g></g></g>'
            '<path d="M6 72V34A26 26 0 0 1 58 34V72Z" fill="none" stroke="currentColor" stroke-width="2.6"/></svg>')


def maroon(uid="", cls=""):
    return ('<svg class="' + cls + '" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
            '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M9 35A23 23 0 0 1 55 35" stroke-width="4.2"/>'
            '<path d="M32 7.4V3.4M13.9 16.9L11.1 14.1M50.1 16.9L52.9 14.1" stroke-width="2.5"/>'
            '<path d="M14 57Q32 41.5 50 57" stroke-width="4.2"/>'
            '<path d="M27.4 33.4L22.6 25.6M36.6 33.4L41.4 25.6" stroke-width="2.4"/></g>'
            '<g fill="currentColor"><circle cx="32" cy="25.6" r="2.9"/><path d="M29 30H35L38.3 44.6H25.7Z"/></g></svg>')


def seal(uid="", cls=""):
    t = f"t{uid}"
    b = f"b{uid}"
    return (f'<svg class="{cls}" viewBox="0 0 96 96" aria-hidden="true" focusable="false">'
            f'<defs><path id="{t}" d="M8.4 48A39.6 39.6 0 0 1 87.6 48"/><path id="{b}" d="M3.4 48A44.6 44.6 0 0 0 92.6 48"/></defs>'
            '<circle cx="48" cy="48" r="46" fill="none" stroke="currentColor" stroke-width="2.2"/>'
            '<circle cx="48" cy="48" r="37" fill="none" stroke="currentColor" stroke-width=".9"/>'
            '<g fill="currentColor" font-family="\'Golos Text\',Arial,sans-serif" font-weight="600" letter-spacing=".9">'
            f'<text font-size="5.5"><textPath href="#{t}" startOffset="50%" text-anchor="middle">ХРАМ ПРЕПОДОБНОГО МАРОНА</textPath></text>'
            f'<text font-size="5.5"><textPath href="#{b}" startOffset="50%" text-anchor="middle">МОСКВА · 1642</textPath></text></g>'
            '<g transform="translate(30 31) scale(.56)"><path fill-rule="evenodd" fill="currentColor" d="' + CHURCH + '"/>'
            '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2">' + CROSS + '</g></g></svg>')


def arka(uid="", cls=""):
    g = f"a{uid}"
    return (f'<svg class="{cls}" viewBox="0 0 48 72" aria-hidden="true" focusable="false">'
            f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2A4A"/>'
            '<stop offset=".52" stop-color="#4F8BC7"/><stop offset="1" stop-color="#D9A441"/></linearGradient></defs>'
            f'<path d="M3 69V27A21 21 0 0 1 45 27V69Z" fill="url(#{g})"/>'
            '<path d="M24 11.5V23M17.5 16H30.5" fill="none" stroke="#F5F7F9" stroke-width="2.4" stroke-linecap="round"/></svg>')


def initial(cls=""):
    return ('<svg class="' + cls + '" viewBox="0 0 64 72" aria-hidden="true" focusable="false">'
            '<path d="M4 70V32A28 28 0 0 1 60 32V70Z" fill="#D9A441"/>'
            '<text x="32" y="60" text-anchor="middle" font-family="Piazzolla,Georgia,serif" font-weight="600" font-size="44" fill="#1B2A4A">М</text></svg>')


STANDALONE = {
    "kupol": ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill-rule="evenodd" fill="#1B2A4A" d="' + CHURCH + '"/>'
              '<g fill="none" stroke="#1B2A4A" stroke-linecap="round">' + CROSS + '</g></svg>'),
    "kupol-sky": ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
                  '<stop offset="0" stop-color="#1B2A4A"/><stop offset=".5" stop-color="#4F8BC7"/><stop offset="1" stop-color="#D9A441"/>'
                  '</linearGradient></defs><path fill-rule="evenodd" fill="url(#g)" d="' + CHURCH + '"/>'
                  '<g fill="none" stroke="#1B2A4A" stroke-linecap="round">' + CROSS + '</g></svg>'),
}
