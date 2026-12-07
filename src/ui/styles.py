"""
Permanent Dark Theme and Institutional UI Styling for Valence.
"""

import streamlit as st

# --- Permanent Dark Theme Enforcement ---
is_dark = True
is_light = False
st.session_state['theme_toggle'] = True

if is_light:
    theme_css_vars = """
        color-scheme: light !important;
        --primary-color: #0284c7 !important;
        --background-color: #f8fafc !important;
        --secondary-background-color: #ffffff !important;
        --text-color: #0f172a !important;
        --bg-main: #f8fafc;
        --bg-gradient: #f8fafc;
        --text-primary: #0f172a;
        --text-secondary: #334155;
        --text-muted: #475569;
        --card-bg: #ffffff;
        --card-border: #cbd5e1;
        --card-shadow: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
        --card-hover-bg: #ffffff;
        --card-hover-border: #94a3b8;
        --input-bg: #ffffff;
        --input-border: #cbd5e1;
        --input-text: #0f172a;
        --header-bg: #ffffff;
        --header-border: #cbd5e1;
        --header-border-left: #0284c7;
        --header-shadow: 0 1px 4px rgba(15, 23, 42, 0.06);
        --edge-bg: #ffffff;
        --edge-border: #cbd5e1;
        --edge-accent: #0284c7;
        --edge-text: #334155;
        --feed-bg: #ffffff;
        --feed-border: #cbd5e1;
        --feed-card-bg: #ffffff;
        --feed-card-border: #e2e8f0;
        --feed-card-hover: #f8fafc;
        --feed-headline: #0f172a;
        --feed-badge-bg: #f1f5f9;
        --feed-badge-border: #cbd5e1;
        --feed-badge-text: #334155;
        --action-btn-bg: rgba(2, 132, 199, 0.12);
        --action-btn-border: rgba(2, 132, 199, 0.35);
        --action-btn-color: #0284c7;
        --action-btn-hover-bg: rgba(2, 132, 199, 0.22);
        --action-btn-hover-border: #0284c7;
        --action-btn-hover-color: #0369a1;
        --metric-green: #059669;
        --metric-red: #dc2626;
        --toggle-track-bg: #cbd5e1;
        --toggle-track-border: #94a3b8;
    """
else:
    theme_css_vars = """
        color-scheme: dark !important;
        --primary-color: #10b981 !important;
        --background-color: #020617 !important;
        --secondary-background-color: #0f172a !important;
        --text-color: #f8fafc !important;
        --bg-main: #020617;
        --bg-gradient: #020617;
        --text-primary: #f8fafc;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
        --card-bg: #0f172a;
        --card-bg-raised: #111c33;
        --card-bg-sunken: #0b1324;
        --card-border: rgba(148, 163, 184, 0.14);
        --card-shadow: 0 1px 0 rgba(255, 255, 255, 0.03) inset, 0 6px 20px rgba(0, 0, 0, 0.35);
        --card-hover-bg: #111c33;
        --card-hover-border: rgba(148, 163, 184, 0.28);
        --input-bg: #0b1324;
        --input-border: rgba(148, 163, 184, 0.18);
        --input-text: #f8fafc;
        --header-bg: linear-gradient(135deg, #0f172a 0%, #111c33 100%);
        --header-border: rgba(148, 163, 184, 0.18);
        --header-border-left: #10b981;
        --header-shadow: 0 1px 0 rgba(255, 255, 255, 0.03) inset, 0 6px 20px rgba(0, 0, 0, 0.35);
        --edge-bg: #0f172a;
        --edge-border: rgba(148, 163, 184, 0.14);
        --edge-accent: #10b981;
        --edge-text: #94a3b8;
        --feed-bg: #0f172a;
        --feed-border: rgba(148, 163, 184, 0.14);
        --feed-card-bg: #0b1324;
        --feed-card-border: rgba(148, 163, 184, 0.10);
        --feed-card-hover: #111c33;
        --feed-headline: #f8fafc;
        --feed-badge-bg: rgba(148, 163, 184, 0.08);
        --feed-badge-border: rgba(148, 163, 184, 0.16);
        --feed-badge-text: #94a3b8;
        --action-btn-bg: rgba(148, 163, 184, 0.08);
        --action-btn-border: rgba(148, 163, 184, 0.20);
        --action-btn-color: #f8fafc;
        --action-btn-hover-bg: rgba(16, 185, 129, 0.15);
        --action-btn-hover-border: #10b981;
        --action-btn-hover-color: #ffffff;
        --metric-green: #10b981;
        --metric-red: #ef4444;
        --accent-green-soft: #34d399;
        --accent-red-soft: #f87171;
        --toggle-track-bg: #1e293b;
        --toggle-track-border: #334155;
        --space-1: 4px;
        --space-2: 8px;
        --space-3: 12px;
        --space-4: 16px;
        --section-gap: 12px;
        --radius-sm: 4px;
        --radius-md: 6px;
        --radius-lg: 10px;
        --fs-micro: 0.68rem;
        --fs-label: 0.72rem;
        --fs-body: 0.85rem;
        --fs-title: 1.05rem;
    """

# --- CSS Theme Injection ---
css_theme_template = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=Montserrat:wght@400;600;700;800&display=swap');
    
    :root, .stApp, html, body {
__THEME_VARS__
    }
    
    html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"] {
        font-family: 'IBM Plex Sans', sans-serif;
        background: var(--bg-gradient) !important;
        background-color: var(--bg-main) !important;
        color: var(--text-primary) !important;
    }
    
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        max-width: 1600px;
        background: transparent !important;
    }
    
    /* Master Vertical Rhythm: Deterministic 10px Spacing Between All Tiers Across Entire Dashboard */
    .block-container > div[data-testid="stVerticalBlock"],
    div[data-testid="stFragment"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stFragment"] div[data-testid="stVerticalBlock"],
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] {
        gap: 10px !important;
    }
    
    /* Professional Headers */
    .main-header, .section-header {
        font-family: 'Montserrat', sans-serif;
        font-weight: 700;
        color: var(--text-primary) !important;
    }
    .section-header {
        font-size: 1.1rem;
        margin-bottom: 15px;
    }
    
    /* Institutional Terminal Neutral Cards */
    .white-card {
        background: var(--card-bg) !important;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 10px !important;
        border: 1px solid var(--card-border) !important;
        box-shadow: var(--card-shadow);
        backdrop-filter: blur(10px);
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .white-card:last-child {
        margin-bottom: 0 !important;
    }
    .white-card:hover {
        background: var(--card-hover-bg) !important;
        border-color: var(--card-hover-border) !important;
    }
    .kpi-card {
        border: 1px solid var(--card-border) !important;
    }
    
    /* Override Streamlit native container and expander border */
    [data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stExpander"],
    details[data-testid="stExpander"] {
        background: var(--card-bg) !important;
        border-radius: 8px !important;
        border: 1px solid var(--card-border) !important;
        box-shadow: var(--card-shadow) !important;
    }
    
    /* Main Dashboard Content Layout (Align Left KPI Cards and Right Chart Bottoms Flush) */
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]),
    div[data-testid="stElementContainer"]:has(.kpi-column-container),
    div[data-testid="stElementContainer"]:has(div[data-testid="stPlotlyChart"]) {
        align-items: stretch !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"] {
        display: flex !important;
        flex-direction: column !important;
        height: 100% !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="stColumn"]:first-child,
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="column"]:first-child {
        display: flex !important;
        flex-direction: column !important;
        height: 100% !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="stColumn"]:first-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="column"]:first-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"] > div[data-testid="stVerticalBlock"] {
        display: flex !important;
        flex-direction: column !important;
        height: 100% !important;
        flex: 1 1 auto !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="stElementContainer"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="element-container"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) .stMarkdown:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="stMarkdown"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) div[data-testid="stMarkdownContainer"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) div[data-testid="stElementContainer"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) div[data-testid="element-container"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) .stMarkdown:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) div[data-testid="stMarkdown"]:has(.kpi-column-container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) div[data-testid="stMarkdownContainer"]:has(.kpi-column-container),
    div:has(> .kpi-column-container),
    div:has(> div > .kpi-column-container),
    div:has(> div > div > .kpi-column-container) {
        height: 100% !important;
        flex: 1 1 auto !important;
        display: flex !important;
        flex-direction: column !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    .kpi-column-container {
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        height: 100% !important;
        min-height: 100% !important;
        flex: 1 1 auto !important;
        gap: 8px !important;
        box-sizing: border-box !important;
    }
    .kpi-column-container .kpi-card {
        flex: 1 1 0px !important;
        margin-bottom: 0 !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        padding: 10px 12px !important;
        box-sizing: border-box !important;
    }
    .kpi-card-content {
        display: flex;
        flex-direction: column;
        gap: 2px;
    }
    /* Right column chart & mini-kpi container: Symmetrical layout with left column */
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) {
        align-items: stretch !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"] {
        display: flex !important;
        flex-direction: column !important;
        align-self: stretch !important;
        height: auto !important;
    }
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"]:last-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"]:last-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"]:last-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"]:last-child > div[data-testid="stVerticalBlock"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"]:last-child div:has(> .st-key-market_optimism_chart_container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"]:last-child div:has(> .st-key-market_optimism_chart_container),
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"]:last-child div:has(> .st-key-market_optimism_chart_container),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"]:last-child div:has(> .st-key-market_optimism_chart_container) {
        display: flex !important;
        flex-direction: column !important;
        height: 100% !important;
        flex: 1 1 auto !important;
    }
    .st-key-market_optimism_chart_container,
    div[data-testid="stVerticalBlock"].st-key-market_optimism_chart_container,
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="stColumn"]:last-child div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="stColumn"]:last-child div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]) > div[data-testid="column"]:last-child div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) > div[data-testid="column"]:last-child div[data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 8px !important;
        box-shadow: var(--card-shadow) !important;
        padding: 14px 18px 14px 18px !important;
        margin: 0 !important;
        box-sizing: border-box !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: flex-start !important;
        height: auto !important;
        min-height: 100% !important;
        flex: 1 1 auto !important;
        gap: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"]),
    div[data-testid="stHorizontalBlock"]:has(.kpi-column-container) {
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
    }
    div[data-testid="stElementContainer"]:has(> div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"])),
    div[data-testid="element-container"]:has(> div[data-testid="stHorizontalBlock"]:has(div[data-testid="stPlotlyChart"])) {
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
    }


    /* Filter Toolbar Card Enclosure (Ultra-Compact, Identical Alignment Across All 5 Columns) */
    .toolbar-label {
        display: flex;
        align-items: center;
        gap: 6px;
        min-height: 16px;
        margin-bottom: 4px;
        font-family: 'Montserrat', sans-serif;
        font-size: var(--fs-label);
        font-weight: 700;
        line-height: 1;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--text-secondary);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .toolbar-label svg {
        flex-shrink: 0;
    }
    .st-key-filter_toolbar_container,
    div[data-testid="stVerticalBlock"].st-key-filter_toolbar_container,
    div[data-testid="stVerticalBlockBorderWrapper"].st-key-filter_toolbar_container,
    div[data-testid="stElementContainer"]:has(.st-key-filter_toolbar_container) {
        margin-top: 0 !important;
        margin-bottom: 0 !important;
    }
    .st-key-filter_toolbar_container,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(div[data-testid="stSelectbox"]) {
        padding: 8px 14px 10px 14px !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        gap: 0 !important;
    }
    .st-key-filter_toolbar_container > div[data-testid="stHorizontalBlock"],
    .st-key-filter_toolbar_container div[data-testid="stHorizontalBlock"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(div[data-testid="stSelectbox"]) > div[data-testid="stHorizontalBlock"] {
        align-items: flex-end !important;
        gap: 8px !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    /* All 5 Filter Columns - Symmetrical & Uniform */
    .st-key-filter_toolbar_container div[data-testid="stColumn"],
    .st-key-filter_toolbar_container div[data-testid="column"],
    div[data-testid="stColumn"]:has(div[data-testid="stSelectbox"]),
    div[data-testid="column"]:has(div[data-testid="stSelectbox"]) {
        display: flex !important;
        flex-direction: column !important;
        justify-content: flex-end !important;
        align-items: stretch !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    .st-key-filter_toolbar_container div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"],
    .st-key-filter_toolbar_container div[data-testid="column"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stColumn"]:has(div[data-testid="stSelectbox"]) > div[data-testid="stVerticalBlock"],
    div[data-testid="column"]:has(div[data-testid="stSelectbox"]) > div[data-testid="stVerticalBlock"] {
        display: flex !important;
        flex-direction: column !important;
        justify-content: flex-end !important;
        gap: 4px !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    .st-key-filter_toolbar_container [data-testid="stElementContainer"],
    div[data-testid="stColumn"]:has(div[data-testid="stSelectbox"]) [data-testid="stElementContainer"],
    div[data-testid="column"]:has(div[data-testid="stSelectbox"]) [data-testid="stElementContainer"] {
        margin: 0 !important;
        padding: 0 !important;
    }
    .st-key-filter_toolbar_container div[data-testid="stMarkdownContainer"],
    div[data-testid="stColumn"]:has(div[data-testid="stSelectbox"]) div[data-testid="stMarkdownContainer"],
    div[data-testid="column"]:has(div[data-testid="stSelectbox"]) div[data-testid="stMarkdownContainer"] {
        margin: 0 !important;
        padding: 0 !important;
    }
    .st-key-filter_toolbar_container div[data-testid="stMarkdownContainer"] > p,
    div[data-testid="stColumn"]:has(div[data-testid="stSelectbox"]) div[data-testid="stMarkdownContainer"] > p,
    div[data-testid="column"]:has(div[data-testid="stSelectbox"]) div[data-testid="stMarkdownContainer"] > p {
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.2 !important;
    }
    div[data-testid="stSelectbox"] {
        margin: 0 !important;
        padding: 0 !important;
    }
    /* Eliminate redundant or collapsed selectbox labels across the board */
    div[data-testid="stSelectbox"] label,
    div[data-testid="stSelectbox"] [data-testid="stWidgetLabel"] {
        display: none !important;
        height: 0 !important;
        min-height: 0 !important;
        max-height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        visibility: hidden !important;
        overflow: hidden !important;
        line-height: 0 !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }
    .st-key-filter_toolbar_container div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    .st-key-filter_toolbar_container div[data-testid="stSelectbox"] div[role="group"],
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    div[data-testid="stSelectbox"] div[role="group"] {
        min-height: 36px !important;
        height: 36px !important;
        padding-top: 2px !important;
        padding-bottom: 2px !important;
    }

    /* Style Streamlit Selectbox Inputs & Overrides (Adobe React-Aria & BaseWeb, Both Themes) */
    html body div[data-testid="stSelectbox"] div[role="group"],
    html body div[data-testid="stSelectbox"] [data-rac][role="group"],
    html body div[data-testid="stSelectbox"] .react-aria-ComboBox div[role="group"],
    html body [data-baseweb="select"],
    html body [data-baseweb="select"] > div,
    html body [data-baseweb="select"] div[role="combobox"],
    html body div[data-testid="stSelectbox"] [data-baseweb="select"],
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] div[role="combobox"] {
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        border: 1px solid var(--input-border) !important;
        border-radius: 6px !important;
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
        box-shadow: none !important;
    }
    html body div[data-testid="stSelectbox"] div[role="group"]:hover,
    html body div[data-testid="stSelectbox"] [data-rac][role="group"]:hover,
    html body div[data-testid="stSelectbox"] div[role="group"]:focus-within,
    html body div[data-testid="stSelectbox"] [data-rac][role="group"]:focus-within,
    html body [data-baseweb="select"] > div:hover,
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover {
        border-color: var(--header-border-left) !important;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.2) !important;
    }
    html body div[data-testid="stSelectbox"] input,
    html body div[data-testid="stSelectbox"] input[role="combobox"],
    html body div[data-testid="stSelectbox"] [data-rac] input,
    html body div[data-testid="stSelectbox"] div[role="group"] input,
    html body [data-baseweb="select"] input,
    html body [data-baseweb="select"] span,
    html body [data-baseweb="select"] div,
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] input,
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] span,
    html body div[data-testid="stSelectbox"] [data-baseweb="select"] div {
        background: transparent !important;
        background-color: transparent !important;
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
    }
    html body div[data-testid="stSelectbox"] button,
    html body div[data-testid="stSelectbox"] button[data-rac],
    html body div[data-testid="stSelectbox"] [data-rac] button {
        background: transparent !important;
        background-color: transparent !important;
        border: none !important;
        color: var(--input-text) !important;
    }
    html body div[data-testid="stSelectbox"] svg,
    html body div[data-testid="stSelectbox"] button svg,
    html body [data-baseweb="select"] svg {
        fill: var(--input-text) !important;
        stroke: var(--input-text) !important;
        color: var(--input-text) !important;
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* Popovers, Menus, Dropdown Options (React-Aria & BaseWeb) */
    html body div.react-aria-Popover,
    html body [data-rac].react-aria-Popover,
    html body div[data-rac][role="listbox"],
    html body div[role="listbox"],
    html body [data-baseweb="popover"],
    html body [data-baseweb="popover"] > div,
    html body [data-baseweb="popover"] ul,
    html body [data-baseweb="menu"],
    html body [data-baseweb="menu"] ul,
    html body ul[role="listbox"],
    html body ul[data-testid="stSelectboxVirtualDropdown"] {
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        border: 1px solid var(--input-border) !important;
        border-radius: 8px !important;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.25) !important;
        padding: 4px !important;
    }
    html body div[data-rac][role="option"],
    html body div.react-aria-ListBoxItem,
    html body div[role="option"],
    html body li[role="option"],
    html body [data-baseweb="popover"] li,
    html body [data-baseweb="menu"] li {
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        color: var(--input-text) !important;
        -webkit-text-fill-color: var(--input-text) !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        border-radius: 4px !important;
        margin-bottom: 2px !important;
        padding: 8px 12px !important;
        transition: all 0.15s ease !important;
        cursor: pointer !important;
    }
    html body div[data-rac][role="option"]:hover,
    html body div[data-rac][role="option"][aria-selected="true"],
    html body div[data-rac][role="option"][data-focused="true"],
    html body div[data-rac][role="option"][data-selected="true"],
    html body div.react-aria-ListBoxItem:hover,
    html body div.react-aria-ListBoxItem[data-selected="true"],
    html body div.react-aria-ListBoxItem[data-focused="true"],
    html body div[role="option"]:hover,
    html body div[role="option"][aria-selected="true"],
    html body li[role="option"]:hover,
    html body li[role="option"][aria-selected="true"],
    html body [data-baseweb="popover"] li:hover,
    html body [data-baseweb="menu"] li:hover {
        background: var(--card-hover-bg) !important;
        background-color: var(--card-hover-bg) !important;
        color: var(--header-border-left) !important;
        -webkit-text-fill-color: var(--header-border-left) !important;
    }

    /* Top Header Banner Card (Unified Single-Enclosure Institutional Layout) */
    .header-banner-card {
        background: var(--header-bg);
        border: 1px solid var(--header-border);
        border-radius: var(--radius-md);
        padding: clamp(10px, 1.8vw, 14px) clamp(12px, 2vw, 18px);
        min-height: 64px;
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        box-sizing: border-box;
        backdrop-filter: blur(10px);
        box-shadow: var(--header-shadow);
        transition: all 0.2s ease;
        margin-bottom: 0 !important;
    }
    .header-brand-section {
        display: flex;
        align-items: center;
        gap: 14px;
        flex-shrink: 0;
    }
    .header-brand-logo {
        filter: drop-shadow(0 0 6px rgba(16, 185, 129, 0.3));
        flex-shrink: 0;
    }
    .header-brand-text {
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-width: 0;
    }
    .header-brand-title-row {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .header-brand-title {
        font-family: 'Montserrat', sans-serif;
        font-size: clamp(1.25rem, 2.4vw, 1.55rem);
        font-weight: 900;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        background: linear-gradient(135deg, #ffffff 30%, #e2e8f0 70%, #6ee7b7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 2px 10px rgba(0,0,0,0.5));
        line-height: 1.1;
    }
    .header-brand-dot {
        display: inline-block;
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 8px #10b981;
    }
    .header-brand-badge {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.32);
        color: var(--accent-green-soft);
        font-size: 0.62rem;
        font-weight: 800;
        padding: 2px 7px;
        border-radius: var(--radius-sm);
        letter-spacing: 0.08em;
        text-transform: uppercase;
        font-family: 'Montserrat', sans-serif;
    }
    .header-brand-sub-row {
        font-size: clamp(0.66rem, 1.2vw, 0.74rem);
        font-weight: 600;
        color: #94a3b8;
        font-family: 'IBM Plex Sans', sans-serif;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-top: 3px;
        display: flex;
        align-items: center;
        gap: 6px;
        white-space: nowrap;
    }
    .header-brand-sub-dot {
        color: rgba(255, 255, 255, 0.25);
    }
    .header-brand-accent {
        color: #34d399;
    }
    .header-telemetry-section {
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
        justify-content: flex-end;
    }
    .header-pill-freshness {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        border-width: 1px;
        border-style: solid;
        padding: 5px 10px;
        border-radius: var(--radius-sm);
        flex-shrink: 0;
        cursor: default;
        white-space: nowrap;
        font-size: 0.72rem;
        font-weight: 700;
        font-family: 'Montserrat', sans-serif;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }
    .header-pill-status {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        border-width: 1px;
        border-style: solid;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        padding: 5px 11px;
        border-radius: var(--radius-sm);
        text-transform: uppercase;
        font-family: 'Montserrat', sans-serif;
        box-shadow: 0 0 10px rgba(16, 185, 129, 0.15);
        flex-shrink: 0;
        white-space: nowrap;
    }
    .header-status-indicator {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 8px #10b981;
        display: inline-block;
    }

    /* Segmented Control & Pills Styling */
    div[data-testid="stSegmentedControl"],
    div[data-testid="stPills"] {
        gap: 4px !important;
        align-items: center !important;
    }
    div[data-testid="stSegmentedControl"] button,
    div[data-testid="stPills"] button {
        background: var(--input-bg) !important;
        border: 1px solid var(--input-border) !important;
        color: var(--text-secondary) !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.74rem !important;
        font-weight: 600 !important;
        border-radius: 6px !important;
        padding: 4px 10px !important;
        transition: all 0.15s ease !important;
    }
    div[data-testid="stSegmentedControl"] button[aria-checked="true"],
    div[data-testid="stSegmentedControl"] button[data-checked="true"],
    div[data-testid="stPills"] button[aria-checked="true"],
    div[data-testid="stPills"] button[data-checked="true"] {
        background: var(--action-btn-bg) !important;
        border-color: var(--header-border-left) !important;
        color: var(--header-border-left) !important;
        font-weight: 700 !important;
    }
    
    /* Popover button styling - Ensure high contrast across both themes */
    div[data-testid="stPopover"] button[data-testid="stPopoverButton"],
    div[data-testid="stPopover"] > button,
    div[data-testid="stPopover"] button,
    .stPopover button {
        background: var(--input-bg) !important;
        background-color: var(--input-bg) !important;
        border: 1px solid var(--input-border) !important;
        color: var(--text-primary) !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
        border-radius: 6px !important;
        height: 36px !important;
        padding: 0 12px !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05) !important;
    }
    div[data-testid="stPopover"] button *,
    .stPopover button * {
        color: var(--text-primary) !important;
        fill: var(--text-primary) !important;
    }
    div[data-testid="stPopover"] button:hover,
    .stPopover button:hover {
        border-color: var(--header-border-left) !important;
        color: var(--header-border-left) !important;
    }

    /* Automated Horizontal Scrolling Ticker for USP Description */
    @keyframes uspTicker {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); }
    }
    details.usp-collapsible {
        background: var(--edge-bg) !important;
        border: 1px solid var(--edge-border) !important;
        border-radius: 8px !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        clear: both !important;
        overflow: hidden !important;
        transition: all 0.2s ease !important;
        box-shadow: var(--card-shadow) !important;
    }
    details.usp-collapsible summary.usp-summary {
        list-style: none !important;
        cursor: pointer !important;
        padding: 8px 14px !important;
        user-select: none !important;
        display: flex !important;
        align-items: center !important;
        width: 100% !important;
        box-sizing: border-box !important;
    }
    details.usp-collapsible summary.usp-summary::-webkit-details-marker,
    details.usp-collapsible summary.usp-summary::marker {
        display: none !important;
    }
    .usp-summary-inner {
        display: flex;
        align-items: center;
        gap: 12px;
        width: 100%;
        overflow: hidden;
    }
    .usp-badge {
        background: rgba(56, 189, 248, 0.15);
        border: 1px solid rgba(56, 189, 248, 0.35);
        color: var(--header-border-left);
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        padding: 3px 8px;
        border-radius: 4px;
        text-transform: uppercase;
        flex-shrink: 0;
    }
    .usp-ticker-wrap {
        overflow: hidden;
        white-space: nowrap;
        position: relative;
        min-width: 0;
        flex: 1 1 auto;
        mask-image: linear-gradient(to right, transparent, black 3%, black 97%, transparent);
        -webkit-mask-image: linear-gradient(to right, transparent, black 3%, black 97%, transparent);
    }
    .usp-ticker-track {
        display: inline-flex;
        align-items: center;
        gap: 20px;
        animation: uspTicker 32s linear infinite;
        white-space: nowrap;
    }
    .usp-ticker-track:hover {
        animation-play-state: paused;
    }
    .usp-ticker-item {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.80rem;
        color: var(--edge-text);
    }
    .usp-expand-btn {
        background: rgba(148, 163, 184, 0.12);
        border: 1px solid rgba(148, 163, 184, 0.3);
        color: var(--text-secondary);
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 4px;
        flex-shrink: 0;
        transition: all 0.2s ease;
    }
    details.usp-collapsible summary.usp-summary:hover .usp-expand-btn {
        background: rgba(16, 185, 129, 0.12);
        border-color: rgba(16, 185, 129, 0.35);
        color: #34d399;
    }
    details.usp-collapsible .usp-collapse-text { display: none; }
    details.usp-collapsible[open] .usp-expand-text { display: none; }
    details.usp-collapsible[open] .usp-collapse-text { display: inline; }
    details.usp-collapsible[open] summary.usp-summary {
        border-bottom: 1px solid var(--edge-border) !important;
    }
    .usp-content {
        padding: 12px 16px !important;
    }
    .usp-chip {
        font-size: 0.65rem;
        font-weight: 700;
        padding: 2px 7px;
        border-radius: var(--radius-sm);
        font-family: 'Montserrat', sans-serif;
        border: 1px solid transparent;
    }
    .usp-chip.green {
        color: var(--accent-green-soft);
        background: rgba(16, 185, 129, 0.12);
        border-color: rgba(16, 185, 129, 0.25);
    }
    .usp-chip.purple {
        color: #a78bfa;
        background: rgba(168, 85, 247, 0.12);
        border-color: rgba(168, 85, 247, 0.25);
    }
    .usp-chip.amber {
        color: #fbbf24;
        background: rgba(245, 158, 11, 0.12);
        border-color: rgba(245, 158, 11, 0.25);
    }

    /* Live Intelligence Feed Demarcated Container Card */
    div[data-testid="stElementContainer"]:has(.st-key-live_intelligence_feed_container),
    div[data-testid="element-container"]:has(.st-key-live_intelligence_feed_container),
    div[data-testid="stElementContainer"].st-key-live_intelligence_feed_container,
    div[data-testid="element-container"].st-key-live_intelligence_feed_container {
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        padding-top: 0 !important;
    }
    .st-key-live_intelligence_feed_container,
    div[data-testid="stVerticalBlock"].st-key-live_intelligence_feed_container,
    div[data-testid="stVerticalBlockBorderWrapper"].st-key-live_intelligence_feed_container,
    .st-key-live_intelligence_feed_container[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-feed_sentiment_pills) {
        display: block !important;
        box-sizing: border-box !important;
        clear: both !important;
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 8px !important;
        box-shadow: var(--card-shadow) !important;
        padding: 12px 16px 14px 16px !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        position: relative !important;
        z-index: 1 !important;
        gap: 6px !important;
    }

    /* Prevent inner double nested border if Streamlit renders child border wrapper */
    .st-key-live_intelligence_feed_container div[data-testid="stVerticalBlockBorderWrapper"]:not(.st-key-live_intelligence_feed_container) {
        border: none !important;
        background: transparent !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    .st-key-live_intelligence_feed_container div[data-testid="stVerticalBlockBorderWrapper"] > div[data-testid="stVerticalBlock"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-feed_sentiment_pills) > div[data-testid="stVerticalBlock"] {
        padding: 0 !important;
        gap: 6px !important;
    }

    /* Inner Header Row: Seamless Single Tile with Zero Nested Borders */
    .st-key-live_intelligence_feed_container div[data-testid="stHorizontalBlock"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-feed_sentiment_pills) div[data-testid="stHorizontalBlock"],
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) {
        align-items: center !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        padding: 0 !important;
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    .st-key-live_intelligence_feed_container div[data-testid="stHorizontalBlock"] div[data-testid="stElementContainer"],
    .st-key-live_intelligence_feed_container div[data-testid="stHorizontalBlock"] div[data-testid="stColumn"],
    .st-key-live_intelligence_feed_container div[data-testid="stHorizontalBlock"] div[data-testid="column"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-feed_sentiment_pills) div[data-testid="stElementContainer"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-feed_sentiment_pills) div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) div[data-testid="stElementContainer"],
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) > div[data-testid="column"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    /* Live Intelligence Feed Header Perfect Vertical Alignment & Distinct Sentiment Color Pills */
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) {
        align-items: center !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        padding-top: 0 !important;
        padding-bottom: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) > div[data-testid="stColumn"],
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) > div[data-testid="column"] {
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) div[data-testid="stElementContainer"] {
        margin: 0 !important;
        padding: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) div[data-testid="stMarkdownContainer"] {
        margin: 0 !important;
        padding: 0 !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.st-key-feed_sentiment_pills) div[data-testid="stMarkdownContainer"] > p {
        margin: 0 !important;
        padding: 0 !important;
    }
    .st-key-feed_sentiment_pills {
        margin: 0 !important;
        padding: 0 !important;
    }
    .st-key-feed_sentiment_pills,
    .st-key-feed_sentiment_pills > div {
        display: flex !important;
        justify-content: flex-end !important;
        align-items: center !important;
        width: 100% !important;
        margin-left: auto !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
    }
    .st-key-feed_sentiment_pills div[data-testid="stPills"],
    .st-key-feed_sentiment_pills div[data-testid="stSegmentedControl"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"],
    .st-key-feed_sentiment_pills div[role="radiogroup"] {
        display: flex !important;
        justify-content: flex-end !important;
        align-items: center !important;
        margin-left: auto !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        padding: 0 !important;
        width: auto !important;
        gap: 6px !important;
    }
    .st-key-feed_sentiment_pills [data-testid="stPills"] button,
    .st-key-feed_sentiment_pills div[role="radiogroup"] > button,
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li button {
        border-radius: 6px !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 0.74rem !important;
        font-weight: 700 !important;
        padding: 4px 12px !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        letter-spacing: 0.02em !important;
    }
    /* 1. All Button (Clean Neutral) */
    .st-key-feed_sentiment_pills button:nth-of-type(1),
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1),
    .st-key-feed_sentiment_pills div[role="radiogroup"] > button:nth-of-type(1),
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button {
        border: 1px solid rgba(255, 255, 255, 0.14) !important;
        color: var(--text-primary) !important;
        background: rgba(255, 255, 255, 0.04) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(1):hover,
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1):hover,
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button:hover {
        border-color: rgba(255, 255, 255, 0.28) !important;
        background: rgba(255, 255, 255, 0.08) !important;
        color: #ffffff !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(1)[aria-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(1)[data-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(1)[aria-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(1)[data-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(1)[data-selected],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1)[aria-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1)[data-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1)[aria-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1)[data-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(1)[data-selected],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button[aria-checked="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button[aria-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button[data-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(1) button[data-selected] {
        background: rgba(255, 255, 255, 0.14) !important;
        border-color: rgba(255, 255, 255, 0.35) !important;
        color: #ffffff !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3) !important;
    }
    /* 2. Bullish Button (Emerald Green Accent) */
    .st-key-feed_sentiment_pills button:nth-of-type(2),
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2),
    .st-key-feed_sentiment_pills div[role="radiogroup"] > button:nth-of-type(2),
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button {
        border: 1px solid rgba(16, 185, 129, 0.4) !important;
        color: #10b981 !important;
        background: rgba(16, 185, 129, 0.08) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(2):hover,
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2):hover,
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button:hover {
        border-color: #10b981 !important;
        background: rgba(16, 185, 129, 0.16) !important;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.25) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(2)[aria-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(2)[data-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(2)[aria-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(2)[data-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(2)[data-selected],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2)[aria-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2)[data-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2)[aria-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2)[data-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(2)[data-selected],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button[aria-checked="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button[aria-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button[data-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(2) button[data-selected] {
        background: rgba(16, 185, 129, 0.28) !important;
        border-color: #10b981 !important;
        color: #34d399 !important;
        box-shadow: 0 0 12px rgba(16, 185, 129, 0.4) !important;
    }
    /* 3. Bearish Button (Crimson Red Accent) */
    .st-key-feed_sentiment_pills button:nth-of-type(3),
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3),
    .st-key-feed_sentiment_pills div[role="radiogroup"] > button:nth-of-type(3),
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button {
        border: 1px solid rgba(239, 68, 68, 0.4) !important;
        color: #f87171 !important;
        background: rgba(239, 68, 68, 0.08) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(3):hover,
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3):hover,
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button:hover {
        border-color: #ef4444 !important;
        background: rgba(239, 68, 68, 0.16) !important;
        box-shadow: 0 0 8px rgba(239, 68, 68, 0.25) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(3)[aria-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(3)[data-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(3)[aria-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(3)[data-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(3)[data-selected],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3)[aria-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3)[data-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3)[aria-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3)[data-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(3)[data-selected],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button[aria-checked="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button[aria-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button[data-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(3) button[data-selected] {
        background: rgba(239, 68, 68, 0.28) !important;
        border-color: #ef4444 !important;
        color: #f87171 !important;
        box-shadow: 0 0 12px rgba(239, 68, 68, 0.4) !important;
    }
    /* 4. Neutral Button (Slate Gray Accent) */
    .st-key-feed_sentiment_pills button:nth-of-type(4),
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4),
    .st-key-feed_sentiment_pills div[role="radiogroup"] > button:nth-of-type(4),
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button {
        border: 1px solid rgba(148, 163, 184, 0.4) !important;
        color: var(--text-muted) !important;
        background: rgba(148, 163, 184, 0.08) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(4):hover,
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4):hover,
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button:hover {
        border-color: #94a3b8 !important;
        background: rgba(148, 163, 184, 0.16) !important;
        color: var(--text-primary) !important;
    }
    .st-key-feed_sentiment_pills button:nth-of-type(4)[aria-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(4)[data-checked="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(4)[aria-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(4)[data-selected="true"],
    .st-key-feed_sentiment_pills button:nth-of-type(4)[data-selected],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4)[aria-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4)[data-checked="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4)[aria-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4)[data-selected="true"],
    .st-key-feed_sentiment_pills [data-testid="stPills"] button:nth-of-type(4)[data-selected],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button[aria-checked="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button[aria-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button[data-selected="true"],
    .st-key-feed_sentiment_pills ul[data-testid="stPills-list"] li:nth-of-type(4) button[data-selected] {
        background: rgba(148, 163, 184, 0.25) !important;
        border-color: #94a3b8 !important;
        color: #cbd5e1 !important;
        box-shadow: 0 0 10px rgba(148, 163, 184, 0.25) !important;
    }
    
    /* Dedicated Mini Index Grid & Card Styling */
    .mini-kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(105px, 1fr));
        gap: 6px;
        margin-top: 10px !important;
        margin-bottom: 0 !important;
        padding-top: 10px !important;
        border-top: 1px solid var(--card-border) !important;
        box-sizing: border-box !important;
        width: 100%;
    }
    .mini-index-card {
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 6px;
        padding: 6px 7px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        box-sizing: border-box;
        box-shadow: var(--card-shadow);
        min-width: 0;
        overflow: hidden;
    }
    .mini-index-card:hover {
        background: var(--card-hover-bg) !important;
        border-color: var(--card-hover-border) !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    /* Metrics & Institutional Typography */
    .metric-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.82rem;
        font-weight: 700;
        color: var(--text-muted) !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 4px;
    }
    .metric-value {
        font-family: 'Montserrat', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        color: var(--text-primary) !important;
        letter-spacing: -0.01em;
        margin-bottom: 2px;
    }
    .metric-hero {
        font-size: 2.35rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
    }
    .metric-sub {
        font-size: 0.84rem;
        font-weight: 500;
        color: var(--text-secondary) !important;
    }
    .green { color: var(--metric-green) !important; }
    .red { color: var(--metric-red) !important; } 
    .gray { color: var(--text-muted) !important; }
    
    .metric-footer {
        font-size: 0.82rem;
        color: var(--text-secondary) !important;
        border-top: 1px solid var(--card-border) !important;
        padding-top: 8px;
        margin-top: 8px;
    }
    
    /* Responsive Design Adjustments */
    @media (max-width: 1180px) {
        .ledger-metrics-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        }
        .ledger-metric-card.highlight {
            grid-column: span 2 !important;
        }
    }

    @media (max-width: 1024px) {
        .metric-value { font-size: 1.35rem; }
        .block-container { padding: 1rem 1rem 2rem 1rem !important; }
    }

    @media (max-width: 960px) {
        /* Responsive Ledger Micro-KPI Grid: 2x2 grid with full-width hero accuracy banner (eliminates asymmetric 5th-card void) */
        .ledger-metrics-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 8px !important;
        }
        .ledger-metric-card.highlight {
            grid-column: 1 / -1 !important;
        }
    }
    
    @media (max-width: 768px) {
        .metric-value { font-size: 1.2rem; }
        .metric-title { font-size: 0.72rem; }
        .white-card { padding: 10px 12px; margin-bottom: 8px; }
        div[data-testid="stHorizontalBlock"] {
            align-items: initial !important;
        }
        div[data-testid="stHorizontalBlock"] > div[data-testid="column"],
        div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"],
        div[data-testid="stColumn"] {
            height: auto !important;
        }
        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] > div[data-testid="stVerticalBlock"],
        div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"] {
            height: auto !important;
            justify-content: flex-start !important;
            flex: initial !important;
        }
        .st-key-market_optimism_chart_container {
            min-height: auto !important;
        }

        /* Responsive KPI column stack */
        .kpi-column-container {
            height: auto !important;
            min-height: auto !important;
        }
        .kpi-column-container .kpi-card {
            flex: initial !important;
            height: auto !important;
            margin-bottom: 8px !important;
        }

        /* Responsive Header Banner Card */
        .header-banner-card {
            flex-direction: column !important;
            align-items: stretch !important;
            gap: 12px !important;
            padding: 12px 14px !important;
        }
        .header-brand-section {
            width: 100% !important;
            gap: 12px !important;
            flex-wrap: nowrap !important; /* Critical: locks logo and brand title horizontally */
        }
        .header-brand-logo {
            width: 38px !important;
            height: 35px !important;
        }
        .header-brand-title {
            font-size: 1.35rem !important;
        }
        .header-brand-sub-row {
            white-space: normal !important;
            line-height: 1.35;
            font-size: 0.65rem !important;
            gap: 5px !important;
        }
        .header-telemetry-section {
            width: 100% !important;
            display: flex !important;
            justify-content: space-between !important;
            gap: 8px !important;
            flex-wrap: wrap !important;
        }
        .header-pill-freshness,
        .header-pill-status {
            flex: 1 1 auto !important;
            min-width: 0 !important;
            white-space: nowrap !important;
            justify-content: center !important;
            font-size: 0.68rem !important;
            padding: 6px 8px !important;
            box-sizing: border-box !important;
        }

        /* Responsive Quantitative Edge Banner (Flex-Order Reorganization) */
        .usp-summary-inner {
            flex-wrap: wrap !important;
            gap: 8px 10px !important;
        }
        .usp-badge {
            order: 1 !important;
            font-size: 0.64rem !important;
            padding: 2px 7px !important;
        }
        .usp-expand-btn {
            order: 2 !important;
            margin-left: auto !important;
            font-size: 0.64rem !important;
            padding: 3px 8px !important;
        }
        .usp-ticker-wrap {
            order: 3 !important;
            width: 100% !important;
            min-width: 0 !important;
            flex: 1 1 100% !important;
            margin-top: 2px !important;
            padding-top: 4px !important;
            border-top: 1px solid rgba(255, 255, 255, 0.05) !important;
        }
        .usp-ticker-item {
            font-size: 0.74rem !important;
        }

        /* Responsive Forward-Test Ledger */
        .ledger-content {
            padding: 10px 12px !important;
        }
        .ledger-governance-strip {
            grid-template-columns: 1fr !important;
            gap: 8px !important;
        }
        .ledger-footer-bar {
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 6px !important;
        }
        .ledger-summary-inner {
            gap: 6px !important;
        }

        /* Responsive Regulatory Disclosures */
        .regulatory-grid {
            grid-template-columns: 1fr !important;
            gap: 10px !important;
        }
        .regulatory-notice-header {
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 8px !important;
        }
        .regulatory-notice-header-left,
        .regulatory-notice-header-right {
            width: 100% !important;
        }
        .regulatory-bullet-item {
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 3px !important;
        }
        .reg-chip {
            min-width: 0 !important;
            margin-top: 0 !important;
            margin-bottom: 2px !important;
        }
        .regulatory-bottom-bar {
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 4px !important;
        }
        .mini-kpi-grid {
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)) !important;
        }
    }

    @media (max-width: 480px) {
        .block-container { padding: 0.75rem 0.5rem 2rem 0.5rem !important; }
        .white-card { padding: 8px 10px; margin-bottom: 8px; }

        .header-banner-card {
            padding: 10px 12px !important;
            gap: 10px !important;
        }
        .header-brand-logo {
            width: 34px !important;
            height: 31px !important;
        }
        .header-brand-title {
            font-size: 1.20rem !important;
        }
        .header-brand-sub-row {
            font-size: 0.58rem !important;
            letter-spacing: 0.02em !important;
        }
        .header-pill-freshness,
        .header-pill-status {
            font-size: 0.64rem !important;
            padding: 5px 6px !important;
            letter-spacing: 0.04em !important;
        }
        .usp-badge,
        .usp-expand-btn {
            font-size: 0.60rem !important;
        }

        /* Responsive Regulatory Disclosures on Mobile */
        .regulatory-notice-card {
            padding: 10px 12px 14px 12px !important;
        }
        .regulatory-subcard {
            padding: 10px 10px !important;
        }
        .regulatory-callout-pill {
            font-size: 0.60rem !important;
            padding: 3px 6px !important;
        }
        .regulatory-bullet-item {
            font-size: 0.72rem !important;
        }
        .regulatory-bottom-bar {
            font-size: 0.64rem !important;
        }
        .regulatory-bottom-right {
            font-size: 0.60rem !important;
        }
        .mini-kpi-grid {
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)) !important;
            gap: 6px !important;
        }
    }

    @media (max-width: 380px) {
        .ledger-metrics-grid {
            grid-template-columns: 1fr !important;
        }
        .ledger-metric-card.highlight {
            grid-column: auto !important;
        }
    }

    /* Hide Streamlit native UI elements */
    header[data-testid="stHeader"] {display: none !important;}
    #MainMenu {display: none !important;}
    footer {display: none !important;}
    [data-testid="collapsedControl"] {display: none !important;}
    
    /* Enhanced Live News Feed Styling */
    .news-feed-scroll {
        background: transparent !important;
        border: none !important;
        padding: 4px 0 0 0;
        max-height: 480px;
        overflow-y: auto;
    }
    .news-feed-scroll::-webkit-scrollbar {
        width: 6px;
    }
    .news-feed-scroll::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.04);
        border-radius: 4px;
    }
    .news-feed-scroll::-webkit-scrollbar-thumb {
        background: rgba(148, 163, 184, 0.35);
        border-radius: 4px;
    }
    .news-feed-scroll::-webkit-scrollbar-thumb:hover {
        background: rgba(148, 163, 184, 0.55);
    }
    
    .news-item-card {
        background: var(--feed-card-bg) !important;
        border: 1px solid var(--feed-card-border) !important;
        border-radius: 6px;
        padding: 12px 14px;
        margin-bottom: 8px;
        transition: all 0.2s ease;
    }
    .news-item-card:hover {
        background: var(--feed-card-hover) !important;
        border-color: rgba(255, 255, 255, 0.16) !important;
        transform: translateY(-1px);
    }
    .news-item-card:last-child {
        margin-bottom: 0;
    }

    /* Public Out-of-Sample Ledger Track Record Collapsible & KPI Grid (Obsidian Institutional Styling) */
    details.ledger-collapsible {
        background: linear-gradient(180deg, var(--card-bg-raised), var(--card-bg)) !important;
        border: 1px solid var(--card-border) !important;
        border-top: 1px solid var(--card-hover-border) !important;
        border-radius: 8px !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        clear: both !important;
        overflow: hidden !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: var(--card-shadow) !important;
        backdrop-filter: blur(12px);
    }
    details.ledger-collapsible:hover {
        border-color: rgba(255, 255, 255, 0.16) !important;
    }
    details.ledger-collapsible summary.ledger-summary {
        list-style: none !important;
        cursor: pointer !important;
        padding: 10px 14px !important;
        user-select: none !important;
        display: flex !important;
        align-items: center !important;
        justify-content: space-between !important;
        width: 100% !important;
        box-sizing: border-box !important;
        background: rgba(255, 255, 255, 0.02);
        transition: background 0.2s ease;
    }
    details.ledger-collapsible summary.ledger-summary:hover {
        background: rgba(255, 255, 255, 0.04);
    }
    details.ledger-collapsible summary.ledger-summary::-webkit-details-marker,
    details.ledger-collapsible summary.ledger-summary::marker {
        display: none !important;
    }
    .ledger-summary-inner {
        display: flex;
        align-items: center;
        gap: 10px;
        flex-wrap: wrap;
        flex: 1 1 auto;
    }
    .ledger-badge {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.12);
        color: #cbd5e1;
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        padding: 3px 8px;
        border-radius: 4px;
        text-transform: uppercase;
        flex-shrink: 0;
    }
    .ledger-summary-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.84rem;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: 0.02em;
        display: flex;
        align-items: center;
        gap: 6px;
    }
    .ledger-quick-stats {
        display: flex;
        align-items: center;
        gap: 6px;
        flex-wrap: wrap;
        margin-left: 4px;
    }
    .ledger-pill {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.65rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        padding: 2px 7px;
        border-radius: 4px;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        color: var(--text-secondary);
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .ledger-pill.green {
        background: rgba(16, 185, 129, 0.10);
        border-color: rgba(16, 185, 129, 0.25);
        color: #34d399;
    }
    .ledger-pill.slate, .ledger-pill.obsidian {
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(255, 255, 255, 0.10);
        color: #cbd5e1;
    }
    .ledger-expand-btn {
        display: inline-flex;
        align-items: center;
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: var(--text-secondary);
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.10);
        padding: 3px 8px;
        border-radius: 4px;
        flex-shrink: 0;
        transition: all 0.2s ease;
    }
    details.ledger-collapsible summary.ledger-summary:hover .ledger-expand-btn {
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(255, 255, 255, 0.18);
        color: #f8fafc;
    }
    details.ledger-collapsible .ledger-collapse-text { display: none; }
    details.ledger-collapsible[open] .ledger-expand-text { display: none; }
    details.ledger-collapsible[open] .ledger-collapse-text { display: inline; }
    details.ledger-collapsible[open] summary.ledger-summary {
        border-bottom: 1px solid var(--card-border) !important;
    }
    .ledger-content {
        padding: 14px 16px 14px 16px !important;
    }

    /* Executive Governance Strip (Visual 3-Tile Row) */
    .ledger-governance-strip {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 10px;
        margin-bottom: 14px;
    }
    .ledger-gov-col {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 6px;
        padding: 10px 12px;
        display: flex;
        flex-direction: column;
        gap: 6px;
        transition: all 0.2s ease;
    }
    .ledger-gov-col:hover {
        background: rgba(255, 255, 255, 0.035);
        border-color: rgba(255, 255, 255, 0.12);
    }
    .ledger-gov-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-family: 'Montserrat', sans-serif;
        font-size: 0.66rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        width: fit-content;
        padding: 2px 7px;
        border-radius: 4px;
    }
    .ledger-gov-pill.amber {
        background: rgba(245, 158, 11, 0.08);
        border: 1px solid rgba(245, 158, 11, 0.22);
        color: #fbbf24;
    }
    .ledger-gov-pill.green {
        background: rgba(16, 185, 129, 0.10);
        border: 1px solid rgba(16, 185, 129, 0.25);
        color: #34d399;
    }
    .ledger-gov-pill.slate, .ledger-gov-pill.obsidian {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.10);
        color: #cbd5e1;
    }
    .ledger-gov-desc {
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.77rem;
        color: #94a3b8;
        line-height: 1.5;
    }
    .ledger-gov-desc strong {
        color: #f8fafc;
    }
    .ledger-gov-desc code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: #cbd5e1;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 1px 4px;
        border-radius: 3px;
    }

    /* 5-Metric Responsive Micro-KPI Grid (Symmetrical 5-column default on desktop) */
    .ledger-metrics-grid {
        display: grid;
        grid-template-columns: repeat(5, minmax(0, 1fr));
        gap: 10px;
        margin-bottom: 12px;
    }
    .ledger-metric-card {
        background: var(--feed-card-bg);
        border: 1px solid var(--card-border);
        border-radius: 6px;
        padding: 10px 12px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        gap: 4px;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .ledger-metric-card:hover {
        background: var(--card-hover-bg);
        border-color: var(--card-hover-border);
        transform: translateY(-1px);
    }
    .ledger-metric-card.highlight {
        border-color: rgba(16, 185, 129, 0.32);
        background: linear-gradient(180deg, var(--card-bg-raised), var(--card-bg));
    }
    .ledger-metric-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 4px;
        margin-bottom: 2px;
    }
    .ledger-metric-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 700;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.04em;
        min-width: 0;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    .ledger-tag {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.60rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        padding: 2px 5px;
        border-radius: 3px;
        text-transform: uppercase;
        white-space: nowrap !important;
        flex-shrink: 0 !important;
    }
    .ledger-tag.slate, .ledger-tag.obsidian {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.10);
        color: #94a3b8;
    }
    .ledger-tag.green {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.28);
        color: #34d399;
    }
    .ledger-tag.amber {
        background: rgba(245, 158, 11, 0.12);
        border: 1px solid rgba(245, 158, 11, 0.28);
        color: #fbbf24;
    }
    .ledger-tag.red {
        background: rgba(239, 68, 68, 0.12);
        border: 1px solid rgba(239, 68, 68, 0.28);
        color: #f87171;
    }
    .ledger-metric-value {
        font-family: 'Montserrat', sans-serif;
        font-size: 1.55rem;
        font-weight: 800;
        color: var(--text-primary);
        letter-spacing: -0.02em;
        line-height: 1.2;
        margin: 2px 0 2px 0;
        font-variant-numeric: tabular-nums;
    }
    .ledger-metric-value.green { color: #34d399; }
    .ledger-metric-value.slate { color: #cbd5e1; }
    .ledger-metric-value.amber { color: #fbbf24; }
    .ledger-metric-value.red { color: #f87171; }

    /* Visual Distribution & Meter Bars */
    .ledger-meter-container {
        height: 5px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.08);
        overflow: hidden;
        margin: 5px 0 4px 0;
    }
    .ledger-meter-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #10b981 0%, #34d399 100%);
        box-shadow: 0 0 6px rgba(16, 185, 129, 0.4);
    }
    .ledger-dist-bar {
        display: flex;
        height: 4px;
        border-radius: 2px;
        overflow: hidden;
        background: rgba(255, 255, 255, 0.06);
        margin: 5px 0 4px 0;
    }
    .ledger-dist-segment.green {
        background: #10b981;
    }
    .ledger-dist-segment.neutral {
        background: #334155;
    }
    .ledger-metric-sub {
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.70rem;
        color: var(--text-muted);
        line-height: 1.3;
        margin-top: auto;
    }

    .ledger-footer-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        padding-top: 10px;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.72rem;
        color: var(--text-muted);
    }
    .ledger-footer-left {
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }
    .ledger-status-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 6px #10b981;
        display: inline-block;
    }
    .ledger-footer-right code {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.70rem;
        color: #94a3b8;
        background: rgba(255, 255, 255, 0.04);
        padding: 2px 5px;
        border-radius: 3px;
    }

    /* Quantitative Research & Regulatory Notice Card (Obsidian Institutional Styling) */
    .regulatory-notice-card {
        background: linear-gradient(180deg, var(--card-bg-raised), var(--card-bg)) !important;
        border: 1px solid var(--card-border) !important;
        border-left: 3px solid var(--card-hover-border) !important;
        border-radius: 8px !important;
        box-shadow: var(--card-shadow) !important;
        backdrop-filter: blur(12px);
        padding: 14px 18px 14px 18px !important;
        margin-top: 0 !important;
        margin-bottom: 0 !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .regulatory-notice-card:hover {
        border-color: var(--card-hover-border) !important;
        border-left-color: var(--text-secondary) !important;
    }
    .regulatory-notice-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 12px;
        padding-bottom: 8px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }
    .regulatory-notice-header-left {
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
    }
    .regulatory-badge {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.12);
        color: #cbd5e1;
        font-family: 'Montserrat', sans-serif;
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        padding: 3px 8px;
        border-radius: 4px;
        text-transform: uppercase;
        white-space: nowrap !important;
        flex-shrink: 0 !important;
    }
    .regulatory-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.80rem;
        font-weight: 700;
        color: var(--text-primary);
        letter-spacing: 0.02em;
    }
    .regulatory-notice-header-right {
        display: flex;
        align-items: center;
        gap: 6px;
        flex-wrap: wrap;
    }
    .regulatory-pill {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.62rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        padding: 2px 7px;
        border-radius: 4px;
        text-transform: uppercase;
        white-space: nowrap !important;
        flex-shrink: 0 !important;
    }
    .regulatory-pill.green {
        background: rgba(16, 185, 129, 0.10);
        border: 1px solid rgba(16, 185, 129, 0.25);
        color: var(--accent-green-soft);
    }
    .regulatory-pill.slate, .regulatory-pill.obsidian {
        background: rgba(148, 163, 184, 0.06);
        border: 1px solid var(--card-border);
        color: var(--text-secondary);
    }
    .regulatory-mono-tag {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.66rem;
        color: var(--text-muted);
        letter-spacing: 0.04em;
        white-space: nowrap !important;
        flex-shrink: 0 !important;
    }
    .regulatory-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr));
        gap: 12px;
        margin-bottom: 12px;
    }
    .regulatory-subcard {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 6px;
        padding: 12px 14px;
        display: flex;
        flex-direction: column;
        gap: 8px;
        transition: all 0.2s ease;
    }
    .regulatory-subcard:hover {
        background: rgba(255, 255, 255, 0.035);
        border-color: rgba(255, 255, 255, 0.12);
    }
    .regulatory-subcard.neutral-border {
        border-left: 2px solid rgba(255, 255, 255, 0.20);
    }
    .regulatory-subcard.amber-border {
        border-left: 2px solid rgba(245, 158, 11, 0.35);
    }
    .regulatory-subcard-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
    }
    .regulatory-subcard-title {
        display: flex;
        align-items: center;
        gap: 6px;
        font-family: 'Montserrat', sans-serif;
        font-size: clamp(0.72rem, 2.5vw, 0.76rem);
        font-weight: 700;
        color: #e2e8f0;
        letter-spacing: 0.02em;
        min-width: 0;
    }
    .regulatory-subcard-badge {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.60rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        padding: 2px 6px;
        border-radius: 3px;
        text-transform: uppercase;
        white-space: nowrap !important;
        flex-shrink: 0 !important;
    }
    .regulatory-subcard-badge.slate, .regulatory-subcard-badge.obsidian {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.10);
        color: #94a3b8;
    }
    .regulatory-subcard-badge.amber {
        background: rgba(245, 158, 11, 0.10);
        border: 1px solid rgba(245, 158, 11, 0.25);
        color: #fbbf24;
    }
    .regulatory-callout-pill {
        font-family: 'Montserrat', sans-serif;
        font-size: clamp(0.60rem, 1.8vw, 0.65rem);
        font-weight: 800;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 4px 8px;
        border-radius: 4px;
        display: block !important;
        width: 100% !important;
        box-sizing: border-box !important;
        text-align: center !important;
    }
    .regulatory-callout-pill.amber {
        background: rgba(245, 158, 11, 0.08);
        border: 1px solid rgba(245, 158, 11, 0.22);
        color: #fbbf24;
    }
    .regulatory-callout-pill.red {
        background: rgba(239, 68, 68, 0.08);
        border: 1px solid rgba(239, 68, 68, 0.22);
        color: var(--accent-red-soft);
    }
    .regulatory-bullet-list {
        display: flex;
        flex-direction: column;
        gap: 6px;
    }
    .regulatory-bullet-item {
        display: flex;
        align-items: flex-start;
        gap: 8px;
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.75rem;
        color: var(--text-secondary);
        line-height: 1.5;
    }
    .reg-chip {
        font-family: 'Montserrat', sans-serif;
        font-size: 0.60rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        padding: 1px 6px;
        border-radius: 3px;
        background: rgba(148, 163, 184, 0.08);
        border: 1px solid var(--card-border);
        color: var(--text-primary);
        flex-shrink: 0 !important;
        white-space: nowrap !important;
        margin-top: 2px;
        min-width: 88px;
        text-align: center;
        box-sizing: border-box;
    }
    .regulatory-bullet-item strong {
        color: var(--text-primary);
    }
    .regulatory-bottom-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 6px;
        padding-top: 8px;
        border-top: 1px solid var(--card-border);
        font-family: 'IBM Plex Sans', sans-serif;
        font-size: 0.68rem;
        color: var(--text-muted);
    }
    .regulatory-bottom-right {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.64rem;
        letter-spacing: 0.05em;
        color: var(--text-muted);
    }
</style>
""".replace("__THEME_VARS__", theme_css_vars)



def get_theme_css(is_dark: bool = True) -> str:
    """Returns the rendered CSS block with active theme variables."""
    return css_theme_template

def inject_global_styles(is_dark: bool = True):
    """Injects master permanent dark theme CSS into Streamlit page."""
    st.session_state['theme_toggle'] = True
    st.markdown(css_theme_template, unsafe_allow_html=True)
