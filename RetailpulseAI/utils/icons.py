"""
Module: Vector SVG Icons and Brand Assets for RetailPulse AI
Precision vector SVGs inspired by Lucide / Feather / Heroicons
tailored for executive enterprise SaaS dashboards.
"""

import re

def _clean_svg(raw_svg: str) -> str:
    """Flatten SVG into a clean single line to prevent Streamlit/CommonMark indentation issues."""
    return re.sub(r'>\s+<', '><', re.sub(r'\s+', ' ', raw_svg).strip())

def get_svg_icon(name: str, size: int = 18, color: str = "currentColor", stroke_width: float = 2.0) -> str:
    """Returns a standalone, inline SVG icon string."""
    icons = {
        "dashboard": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <rect width="7" height="9" x="3" y="3" rx="1.5"/>
            <rect width="7" height="5" x="14" y="3" rx="1.5"/>
            <rect width="7" height="9" x="14" y="12" rx="1.5"/>
            <rect width="7" height="5" x="3" y="16" rx="1.5"/>
        </svg>''',
        "analytics": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 3v18h18"/>
            <path d="m19 9-5 5-4-4-5 5"/>
            <circle cx="19" cy="9" r="1.5" fill="{color}"/>
        </svg>''',
        "report": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/>
            <polyline points="14 2 14 8 20 8"/>
            <line x1="16" x2="8" y1="13" y2="13"/>
            <line x1="16" x2="8" y1="17" y2="17"/>
            <line x1="10" x2="8" y1="9" y2="9"/>
        </svg>''',
        "download": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
            <polyline points="7 10 12 15 17 10"/>
            <line x1="12" x2="12" y1="15" y2="3"/>
        </svg>''',
        "database": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <ellipse cx="12" cy="5" rx="9" ry="3"/>
            <path d="M3 5v14c0 1.66 4.03 3 9 3s9-1.34 9-3V5"/>
            <path d="M3 12c0 1.66 4.03 3 9 3s9-1.34 9-3"/>
        </svg>''',
        "architecture": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <rect width="18" height="18" x="3" y="3" rx="2"/>
            <path d="M9 3v18"/>
            <path d="M15 3v18"/>
            <path d="M3 9h18"/>
            <path d="M3 15h18"/>
        </svg>''',
        "spark": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
        </svg>''',
        "bell": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/>
            <path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>
            <circle cx="18" cy="5" r="2.5" fill="#EF4444" stroke="#FFFFFF" stroke-width="1.5"/>
        </svg>''',
        "user": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/>
            <circle cx="12" cy="7" r="4"/>
        </svg>''',
        "alert": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/>
            <line x1="12" x2="12" y1="9" y2="13"/>
            <line x1="12" x2="12.01" y1="17" y2="17"/>
        </svg>''',
        "search": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="11" cy="11" r="8"/>
            <path d="m21 21-4.3-4.3"/>
        </svg>''',
        "trending_up": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/>
            <polyline points="16 7 22 7 22 13"/>
        </svg>''',
        "trending_down": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/>
            <polyline points="16 17 22 17 22 11"/>
        </svg>''',
        "chevron_down": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="6 9 12 15 18 9"/>
        </svg>''',
        "currency": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M6 3h12"/>
            <path d="M6 8h12"/>
            <path d="M6 13l7 8"/>
            <path d="M6 13h3a4 4 0 0 0 0-8"/>
        </svg>''',
        "percent": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <line x1="19" x2="5" y1="5" y2="19"/>
            <circle cx="6.5" cy="6.5" r="2.5"/>
            <circle cx="17.5" cy="17.5" r="2.5"/>
        </svg>''',
        "filter": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/>
        </svg>''',
        "close": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" x2="6" y1="6" y2="18"/>
            <line x1="6" x2="18" y1="6" y2="18"/>
        </svg>''',
        "store": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/>
            <path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/>
            <path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/>
            <path d="M2 7h20"/>
            <path d="M22 7a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2"/>
        </svg>''',
        "settings": f'''<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke_width}" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/>
            <circle cx="12" cy="12" r="3"/>
        </svg>'''
    }
    raw = icons.get(name, "")
    return _clean_svg(raw) if raw else ""

def get_brand_logo_svg(size: int = 40, variant: str = "bag") -> str:
    """
    Returns a clean, modern, and professional SVG logo for RetailPulse AI.
    Domain symbology:
    - Retail: Sleek commerce silhouette (Shopping Bag or Storefront Canopy)
    - Pulse: Dynamic upward ECG cardiogram wave representing live sales & margin telemetry
    - AI: Glowing precision intelligence beacon at the growth peak
    """
    if variant == "storefront":
        raw = f'''<svg width="{size}" height="{size}" viewBox="0 0 44 44" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="rpBgGrad_{size}" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#0F172A"/>
                    <stop offset="100%" stop-color="#1E293B"/>
                </linearGradient>
                <linearGradient id="rpBorderGrad_{size}" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.4"/>
                    <stop offset="100%" stop-color="#10B981" stop-opacity="0.3"/>
                </linearGradient>
                <linearGradient id="rpPulseGrad_{size}" x1="0%" y1="100%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#10B981"/>
                    <stop offset="50%" stop-color="#06B6D4"/>
                    <stop offset="100%" stop-color="#38BDF8"/>
                </linearGradient>
            </defs>
            <!-- Squircle Canvas -->
            <rect width="44" height="44" rx="10.5" fill="url(#rpBgGrad_{size})"/>
            <rect x="0.75" y="0.75" width="42.5" height="42.5" rx="9.75" stroke="url(#rpBorderGrad_{size})" stroke-width="1.2"/>
            
            <!-- Storefront Canopy -->
            <path d="M12 17.5L14.5 12H29.5L32 17.5" stroke="#38BDF8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M12 17.5C12 19 14.5 19 14.5 17.5C14.5 19 17 19 17 17.5C17 19 19.5 19 19.5 17.5C19.5 19 22 19 22 17.5C22 19 24.5 19 24.5 17.5C24.5 19 27 19 27 17.5C27 19 29.5 19 29.5 17.5C29.5 19 32 19 32 17.5" stroke="#0284C7" stroke-width="1.4" fill="rgba(2, 132, 199, 0.15)"/>
            
            <!-- Store Frame -->
            <path d="M13.5 19V32H30.5V19" stroke="#334155" stroke-width="1.4" stroke-linecap="round"/>
            
            <!-- Upward Pulse Wave -->
            <path d="M9.5 28.5L14 24L17.5 27.5L21.5 18L24.5 25L32.5 13" stroke="url(#rpPulseGrad_{size})" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
            
            <!-- AI Peak Beacon -->
            <circle cx="32.5" cy="13" r="2.8" fill="#38BDF8" fill-opacity="0.3"/>
            <circle cx="32.5" cy="13" r="1.6" fill="#38BDF8"/>
            <circle cx="32.5" cy="13" r="0.7" fill="#FFFFFF"/>
        </svg>'''
    else:
        # Clean, minimalist geometric logo: ascending retail bars + crisp pulse line
        raw = f'''<svg width="{size}" height="{size}" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="rpSimpleGrad_{size}" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#2563EB"/>
                    <stop offset="100%" stop-color="#1E3A8A"/>
                </linearGradient>
            </defs>
            <rect width="40" height="40" rx="10" fill="url(#rpSimpleGrad_{size})"/>
            <rect x="0.75" y="0.75" width="38.5" height="38.5" rx="9.25" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="1.2"/>
            <rect x="10" y="22" width="4.5" height="9" rx="1.5" fill="#93C5FD"/>
            <rect x="17.75" y="17" width="4.5" height="14" rx="1.5" fill="#BFDBFE"/>
            <rect x="25.5" y="12" width="4.5" height="19" rx="1.5" fill="#FFFFFF"/>
            <path d="M10 18.5L17.5 13L22.5 15.5L30 9.5" stroke="#34D399" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="30" cy="9.5" r="2.2" fill="#34D399"/>
        </svg>'''
    return _clean_svg(raw)
