"""
GreenOps AI  —  Multi-page Cloud Sustainability Platform
Xebia Sustainability Hackathon
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ══════════════════════════════════════════════════════════════
# PAGE CONFIG  (must be first Streamlit call)
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="GreenOps AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════
# SESSION STATE DEFAULTS
# ══════════════════════════════════════════════════════════════
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ══════════════════════════════════════════════════════════════
# THEME TOKENS
# ══════════════════════════════════════════════════════════════
THEMES = {
    "dark": {
        "bg":           "#0f1117",
        "sidebar_bg":   "#0a0d14",
        "card_bg":      "#161b27",
        "card_border":  "#1f2d3d",
        "text":         "#f0f4f8",
        "text_muted":   "#6b7a99",
        "text_dim":     "#3d4f6e",
        "plotly":       "plotly_dark",
        "grid":         "#1f2d3d",
        "chart_text":   "#6b7a99",
    },
    "light": {
        "bg":           "#f8fafb",
        "sidebar_bg":   "#ffffff",
        "card_bg":      "#ffffff",
        "card_border":  "#e2e8f0",
        "text":         "#0f172a",
        "text_muted":   "#64748b",
        "text_dim":     "#cbd5e1",
        "plotly":       "plotly_white",
        "grid":         "#e2e8f0",
        "chart_text":   "#64748b",
    },
}

GREEN_PRIMARY   = "#22c55e"
GREEN_DARK      = "#16a34a"
GREEN_DARKER    = "#15803d"
GREEN_BG_SOFT   = "rgba(34,197,94,0.08)"
GREEN_BG_MED    = "rgba(34,197,94,0.15)"
AMBER           = "#f59e0b"
RED             = "#ef4444"
BLUE            = "#3b82f6"
CYAN            = "#06b6d4"
PURPLE          = "#a78bfa"

CHART_PALETTE   = [GREEN_PRIMARY, BLUE, CYAN, AMBER, PURPLE, "#f472b6", "#34d399", "#fb923c"]

def T():
    """Return current theme dict."""
    return THEMES[st.session_state.theme]

# ══════════════════════════════════════════════════════════════
# GLOBAL CSS  (theme-aware via CSS variables)
# ══════════════════════════════════════════════════════════════
def inject_css():
    t = T()
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ─── Root tokens ─── */
:root {{
  --bg:          {t['bg']};
  --sidebar-bg:  {t['sidebar_bg']};
  --card-bg:     {t['card_bg']};
  --card-border: {t['card_border']};
  --text:        {t['text']};
  --muted:       {t['text_muted']};
  --dim:         {t['text_dim']};
  --green:       {GREEN_PRIMARY};
  --green-dark:  {GREEN_DARK};
  --green-bg:    {GREEN_BG_SOFT};
}}

/* ─── Global reset ─── */
html, body, [class*="css"] {{
  background-color: var(--bg) !important;
  color: var(--text) !important;
  font-family: 'Plus Jakarta Sans', sans-serif !important;
}}

/* ─── Main content padding ─── */
.block-container {{
  padding: 0 2.5rem 3rem 2.5rem !important;
  max-width: 100% !important;
}}

/* ─── Sidebar ─── */
section[data-testid="stSidebar"] {{
  background-color: var(--sidebar-bg) !important;
  border-right: 1px solid var(--card-border) !important;
}}
section[data-testid="stSidebar"] > div {{
  padding: 0 !important;
}}
section[data-testid="stSidebar"] .block-container {{
  padding: 0 !important;
}}

/* ─── Nav buttons ─── */
.nav-btn {{
  display: flex;
  align-items: center;
  gap: 0.75rem;
  width: 100%;
  padding: 0.7rem 1.25rem;
  border-radius: 8px;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--muted);
  cursor: pointer;
  transition: all 0.15s ease;
  border: none;
  background: none;
  text-align: left;
  margin-bottom: 2px;
}}
.nav-btn:hover {{
  background: var(--green-bg);
  color: var(--green);
}}
.nav-btn.active {{
  background: {GREEN_BG_MED};
  color: var(--green);
  font-weight: 600;
}}
.nav-icon {{ font-size: 1rem; width: 1.25rem; text-align: center; }}

/* ─── Horizontal nav pills ─── */
.hnav-bar {{
  display: flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.5rem 0;
  margin-bottom: 1.75rem;
  border-bottom: 1px solid var(--card-border);
  flex-wrap: wrap;
}}
.hnav-pill {{
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.38rem 0.9rem;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  border: 1px solid var(--card-border);
  color: var(--muted);
  background: var(--card-bg);
  transition: all 0.15s;
  white-space: nowrap;
}}
.hnav-pill:hover {{ border-color: var(--green); color: var(--green); }}
.hnav-pill.active {{
  background: {GREEN_BG_MED};
  border-color: var(--green);
  color: var(--green);
}}

/* ─── KPI cards ─── */
.kpi-card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px;
  padding: 1.5rem 1.6rem;
  position: relative;
  overflow: hidden;
  transition: box-shadow 0.2s;
}}
.kpi-card:hover {{ box-shadow: 0 4px 24px rgba(34,197,94,0.08); }}
.kpi-card-accent {{
  position: absolute; top: 0; left: 0; right: 0; height: 3px;
  background: linear-gradient(90deg, {GREEN_PRIMARY}, {CYAN});
  border-radius: 14px 14px 0 0;
}}
.kpi-label  {{ font-size: 0.72rem; color: var(--muted); letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 0.6rem; font-weight: 600; }}
.kpi-value  {{ font-size: 2.1rem; font-weight: 800; line-height: 1; margin-bottom: 0.35rem; color: var(--text); }}
.kpi-unit   {{ font-size: 0.72rem; color: var(--muted); margin-bottom: 0.4rem; }}
.kpi-delta-pos {{ color: {GREEN_PRIMARY}; font-size: 0.78rem; font-weight: 600; }}
.kpi-delta-neg {{ color: {RED}; font-size: 0.78rem; font-weight: 600; }}

/* ─── Section header ─── */
.sh {{
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
  padding-bottom: 0.75rem;
  margin: 2rem 0 1.25rem 0;
  border-bottom: 1px solid var(--card-border);
}}

/* ─── Generic card ─── */
.card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px;
  padding: 1.4rem 1.6rem;
}}

/* ─── Insight / alert chips ─── */
.insight-card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-left: 3px solid var(--green);
  border-radius: 10px;
  padding: 1rem 1.1rem;
  height: 100%;
}}
.insight-label {{ font-size: 0.68rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.3rem; font-weight: 600; }}
.insight-value {{ font-size: 0.95rem; font-weight: 700; color: var(--text); }}

.alert-card {{
  border-radius: 10px;
  padding: 1rem 1.2rem;
  margin-bottom: 0.75rem;
  border: 1px solid;
  border-left-width: 3px;
}}
.alert-high {{ background: rgba(239,68,68,0.06);  border-color: rgba(239,68,68,0.25); border-left-color: {RED}; }}
.alert-med  {{ background: rgba(245,158,11,0.06); border-color: rgba(245,158,11,0.25); border-left-color: {AMBER}; }}
.alert-low  {{ background: rgba(34,197,94,0.06);  border-color: rgba(34,197,94,0.25);  border-left-color: {GREEN_PRIMARY}; }}
.alert-title {{ font-weight: 700; font-size: 0.88rem; color: var(--text); }}
.alert-body  {{ font-size: 0.78rem; color: var(--muted); margin-top: 0.25rem; line-height: 1.5; }}

/* ─── Hero ─── */
.hero {{
  background: linear-gradient(135deg, var(--card-bg) 0%, var(--bg) 100%);
  border: 1px solid var(--card-border);
  border-radius: 18px;
  padding: 2.5rem 2.8rem;
  margin-bottom: 2rem;
  position: relative;
  overflow: hidden;
}}
.hero::after {{
  content: '🌿';
  position: absolute;
  right: 2rem; top: 50%;
  transform: translateY(-50%);
  font-size: 5rem;
  opacity: 0.07;
}}
.hero-eyebrow {{ font-size: 0.72rem; color: {GREEN_PRIMARY}; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.6rem; }}
.hero-title   {{ font-size: 2rem; font-weight: 800; color: var(--text); line-height: 1.15; margin-bottom: 0.5rem; }}
.hero-sub     {{ font-size: 0.95rem; color: var(--muted); max-width: 480px; line-height: 1.6; }}
.hero-badge   {{
  display: inline-flex; align-items: center; gap: 0.4rem;
  background: {GREEN_BG_SOFT}; border: 1px solid rgba(34,197,94,0.25);
  border-radius: 999px; padding: 0.3rem 0.9rem;
  font-size: 0.72rem; font-weight: 600; color: {GREEN_PRIMARY};
  margin-top: 1rem;
}}

/* ─── Score ring colours ─── */
.score-a {{ color: {GREEN_PRIMARY}; }}
.score-b {{ color: #84cc16; }}
.score-c {{ color: {AMBER}; }}
.score-d {{ color: #f97316; }}
.score-f {{ color: {RED}; }}

/* ─── Chat ─── */
.chat-bubble-user {{
  background: {GREEN_BG_MED};
  border: 1px solid rgba(34,197,94,0.2);
  border-radius: 14px 14px 4px 14px;
  padding: 0.75rem 1rem;
  margin: 0.5rem 0;
  font-size: 0.875rem;
  max-width: 75%;
  margin-left: auto;
  color: var(--text);
}}
.chat-bubble-ai {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px 14px 14px 4px;
  padding: 0.75rem 1rem;
  margin: 0.5rem 0;
  font-size: 0.875rem;
  max-width: 80%;
  color: var(--text);
}}

/* ─── Recommendation card ─── */
.rec-card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 12px;
  padding: 1.25rem 1.4rem;
  height: 100%;
  transition: box-shadow 0.2s;
}}
.rec-card:hover {{ box-shadow: 0 4px 20px rgba(34,197,94,0.07); }}
.rec-tag {{
  display: inline-block;
  background: {GREEN_BG_SOFT}; color: {GREEN_PRIMARY};
  border: 1px solid rgba(34,197,94,0.2);
  border-radius: 999px; padding: 0.15rem 0.65rem;
  font-size: 0.65rem; font-weight: 700; letter-spacing: 0.06em;
  text-transform: uppercase; margin-bottom: 0.6rem;
}}
.rec-title  {{ font-size: 0.93rem; font-weight: 700; color: var(--text); margin-bottom: 0.4rem; }}
.rec-body   {{ font-size: 0.8rem; color: var(--muted); line-height: 1.55; }}
.rec-saving {{ font-size: 0.78rem; font-weight: 700; color: {GREEN_PRIMARY}; margin-top: 0.6rem; }}

/* ─── What-if ─── */
.sim-card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px;
  padding: 1.6rem;
  text-align: center;
}}
.sim-label {{ font-size: 0.7rem; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.5rem; }}
.sim-value {{ font-size: 2rem; font-weight: 800; color: var(--text); }}
.sim-unit  {{ font-size: 0.75rem; color: var(--muted); margin-top: 0.2rem; }}

/* ─── Footer ─── */
.footer {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px;
  padding: 1.75rem 2rem;
  text-align: center;
  margin-top: 3rem;
}}

/* ─── Streamlit overrides ─── */
#MainMenu, footer, header {{ visibility: hidden; }}
.stDeployButton {{ display: none; }}
div[data-testid="stVerticalBlock"] > div {{ gap: 0 !important; }}
.stPlotlyChart {{ border-radius: 12px; overflow: hidden; }}

/* ─── Sliders ─── */
.stSlider [data-baseweb="slider"] .css-1gv0vcd {{ background: {GREEN_PRIMARY} !important; }}

/* ─── Streamlit button reset for nav ─── */
div[data-testid="stSidebar"] .stButton > button {{
  background: none !important;
  border: none !important;
  box-shadow: none !important;
  text-align: left !important;
  width: 100% !important;
  justify-content: flex-start !important;
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: 0.875rem !important;
  font-weight: 500 !important;
  color: var(--muted) !important;
  padding: 0.65rem 1.25rem !important;
  border-radius: 8px !important;
  margin-bottom: 2px !important;
  transition: all 0.15s !important;
}}
div[data-testid="stSidebar"] .stButton > button:hover {{
  background: {GREEN_BG_SOFT} !important;
  color: {GREEN_PRIMARY} !important;
}}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# DATA LOADERS
# ══════════════════════════════════════════════════════════════
@st.cache_data
def load_usage(path="data/cloud_usage.csv"):
    df = pd.read_csv(path, parse_dates=["date"])
    df.dropna(inplace=True)
    df["month"] = df["date"].dt.to_period("M")
    return df

@st.cache_data
def load_forecast(path="data/forecast_output.csv"):
    df = pd.read_csv(path, parse_dates=["date"])
    return df

# ══════════════════════════════════════════════════════════════
# SHARED CHART UTILITIES
# ══════════════════════════════════════════════════════════════
def base_layout(title="", h=360):
    t = T()
    return dict(
        title=dict(text=title, font=dict(size=13, color=t["text"], family="Plus Jakarta Sans"), x=0.02),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=t["chart_text"], family="Plus Jakarta Sans", size=11),
        height=h,
        margin=dict(l=12, r=12, t=42, b=12),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor=t["card_border"], borderwidth=1),
        xaxis=dict(gridcolor=t["grid"], showgrid=True, zeroline=False),
        yaxis=dict(gridcolor=t["grid"], showgrid=True, zeroline=False),
    )

# ══════════════════════════════════════════════════════════════
# GREEN SCORE
# ══════════════════════════════════════════════════════════════
def compute_green_score(df):
    if df.empty:
        return "N/A", 0.0
    avg_cpu = df["cpu_utilization"].mean()
    util_score = min(avg_cpu / 80 * 100, 100)
    total_energy = df["energy_kwh"].sum()
    total_co2e   = df["co2e"].sum()
    ci = total_co2e / total_energy if total_energy > 0 else 1.0
    carbon_score = max(0, min(100, (0.7 - ci) / 0.4 * 100))
    cost_per_vm  = df["cost"].sum() / max(df["vm_count"].sum(), 1)
    cost_score   = max(0, min(100, 100 - (cost_per_vm - 1) / 4 * 100))
    composite    = 0.40 * util_score + 0.30 * carbon_score + 0.30 * cost_score
    grade = "A" if composite >= 85 else "B" if composite >= 70 else "C" if composite >= 55 else "D" if composite >= 40 else "F"
    return grade, round(composite, 1)

# ══════════════════════════════════════════════════════════════
# SIDEBAR NAV
# ══════════════════════════════════════════════════════════════
PAGES = [
    ("🏠", "Dashboard"),
    ("📈", "Forecast & Prediction"),
    ("💡", "Recommendations"),
    ("🏆", "Green Score"),
    ("🔮", "What-If Simulator"),
    ("🤖", "AI Assistant"),
]

def render_sidebar():
    t = T()
    with st.sidebar:
        # Brand
        st.markdown(f"""
        <div style="padding: 1.75rem 1.5rem 1.25rem;">
          <div style="display:flex; align-items:center; gap:0.6rem;">
            <div style="width:32px;height:32px;background:linear-gradient(135deg,{GREEN_PRIMARY},{GREEN_DARKER});
                 border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1rem;">🌿</div>
            <div>
              <div style="font-size:1rem;font-weight:800;color:{GREEN_PRIMARY};letter-spacing:-0.01em;">GreenOps AI</div>
              <div style="font-size:0.65rem;color:{t['text_muted']};margin-top:-1px;">Cloud Sustainability Platform</div>
            </div>
          </div>
        </div>
        <div style="height:1px;background:var(--card-border);margin: 0 1rem 1rem;"></div>
        <div style="padding: 0 0.75rem; font-size:0.62rem; font-weight:700; color:var(--dim);
             letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.5rem; padding-left:1.25rem;">
          Navigation
        </div>
        """, unsafe_allow_html=True)

        for icon, label in PAGES:
            is_active = st.session_state.page == label
            btn_style = f"""
                display:flex;align-items:center;gap:0.7rem;width:100%;
                padding:0.65rem 1.25rem;border-radius:8px;font-size:0.875rem;
                font-weight:{'600' if is_active else '500'};
                color:{'#22c55e' if is_active else t['text_muted']};
                background:{'rgba(34,197,94,0.1)' if is_active else 'none'};
                border:none;cursor:pointer;text-align:left;margin-bottom:2px;
            """
            if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
                st.session_state.page = label
                st.rerun()

        # Theme toggle
        st.markdown(f"""
        <div style="height:1px;background:var(--card-border);margin:1.25rem 1rem 1rem;"></div>
        <div style="padding: 0 1rem; font-size:0.62rem; font-weight:700; color:var(--dim);
             letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.75rem; padding-left:1.25rem;">
          Appearance
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("☀ Light", use_container_width=True, key="light_btn"):
                st.session_state.theme = "light"
                st.rerun()
        with col2:
            if st.button("🌙 Dark", use_container_width=True, key="dark_btn"):
                st.session_state.theme = "dark"
                st.rerun()

        st.markdown(f"""
        <div style="padding: 1.5rem 1.25rem 1rem; margin-top:auto;">
          <div style="font-size:0.68rem; color:var(--dim); line-height:1.6;">
            v2.0 · Xebia Hackathon<br>
            <span style="color:{GREEN_PRIMARY};">● Live</span> · cloud_usage.csv
          </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# HORIZONTAL NAV PILLS
# ══════════════════════════════════════════════════════════════
def render_hnav():
    t = T()
    pill_cols = st.columns(len(PAGES) + 1)
    for i, (icon, label) in enumerate(PAGES):
        with pill_cols[i]:
            active = st.session_state.page == label
            pill_bg    = GREEN_BG_MED if active else t["card_bg"]
            pill_color = GREEN_PRIMARY if active else t["text_muted"]
            pill_border = GREEN_PRIMARY if active else t["card_border"]
            if st.button(
                f"{icon} {label}",
                key=f"hnav_{label}",
                use_container_width=True,
                help=label,
            ):
                st.session_state.page = label
                st.rerun()

    # Override button styles for hnav pills inline
    st.markdown(f"""
    <style>
    /* Scope hnav styles to the special buttons rendered above */
    div[data-testid="stHorizontalBlock"] .stButton > button {{
      background: {t['card_bg']} !important;
      border: 1px solid {t['card_border']} !important;
      border-radius: 999px !important;
      font-size: 0.78rem !important;
      font-weight: 600 !important;
      color: {t['text_muted']} !important;
      padding: 0.35rem 0.5rem !important;
      transition: all 0.15s !important;
    }}
    div[data-testid="stHorizontalBlock"] .stButton > button:hover {{
      border-color: {GREEN_PRIMARY} !important;
      color: {GREEN_PRIMARY} !important;
    }}
    </style>
    """, unsafe_allow_html=True)
    st.markdown('<div style="height:1.5rem;"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# ██████  PAGE 1 — DASHBOARD
# ══════════════════════════════════════════════════════════════
def page_dashboard(df_full):
    t = T()

    # ── Hero ──
    total_co2e = df_full["co2e"].sum()
    grade, score = compute_green_score(df_full)
    st.markdown(f"""
    <div class="hero">
      <div class="hero-eyebrow">🌿 GreenOps AI Platform</div>
      <div class="hero-title">GreenOps AI Dashboard</div>
      <div class="hero-sub">Predict, Optimize and Reduce Cloud Carbon Footprint across your entire cloud estate.</div>
      <div>
        <span class="hero-badge">● Live Data</span>
        <span class="hero-badge" style="margin-left:0.5rem;">Green Score: <strong>{grade}</strong></span>
        <span class="hero-badge" style="margin-left:0.5rem;">Total CO₂e: {total_co2e:,.0f} kg</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs ──
    st.markdown('<div class="sh">Key Performance Indicators</div>', unsafe_allow_html=True)
    _render_kpis(df_full, df_full)

    st.markdown('<div style="height:0.25rem;"></div>', unsafe_allow_html=True)

    # ── Trends ──
    st.markdown('<div class="sh">Emissions & Cost Trends</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        st.plotly_chart(_chart_carbon_trend(df_full), use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.plotly_chart(_chart_cost_trend(df_full), use_container_width=True, config={"displayModeBar": False})

    # ── Regional & Service ──
    st.markdown('<div class="sh">Regional & Service Breakdown</div>', unsafe_allow_html=True)
    c3, c4 = st.columns(2, gap="medium")
    with c3:
        st.plotly_chart(_chart_carbon_by_region(df_full), use_container_width=True, config={"displayModeBar": False})
    with c4:
        st.plotly_chart(_chart_cost_pie(df_full), use_container_width=True, config={"displayModeBar": False})

    # ── Projects & Providers ──
    st.markdown('<div class="sh">Project & Provider Intelligence</div>', unsafe_allow_html=True)
    c5, c6 = st.columns(2, gap="medium")
    with c5:
        st.plotly_chart(_chart_project_rank(df_full), use_container_width=True, config={"displayModeBar": False})
    with c6:
        st.plotly_chart(_chart_provider_cmp(df_full), use_container_width=True, config={"displayModeBar": False})

    # ── Insights ──
    st.markdown('<div class="sh">Executive Insights</div>', unsafe_allow_html=True)
    _render_insights(df_full)

    # ── Alerts ──
    st.markdown('<div class="sh">AI Sustainability Alerts</div>', unsafe_allow_html=True)
    _render_alerts(df_full)

    _footer()


# ══════════════════════════════════════════════════════════════
# ██████  PAGE 2 — FORECAST & PREDICTION
# ══════════════════════════════════════════════════════════════
def page_forecast(df_forecast):
    t = T()

    st.markdown(f"""
    <div class="hero" style="margin-bottom:1.5rem;">
      <div class="hero-eyebrow">📈 ML Forecasting Module</div>
      <div class="hero-title">Carbon Forecast & Prediction</div>
      <div class="hero-sub">Historical trends and predicted emissions trajectory from your team's ML model.</div>
      <span class="hero-badge" style="margin-top:0.75rem;">Frontend visualization only — model by ML team</span>
    </div>
    """, unsafe_allow_html=True)

    if df_forecast.empty:
        st.warning("⚠️ forecast_output.csv not found or empty.")
        return

    hist = df_forecast[df_forecast["actual_co2e"].notna()]
    fut  = df_forecast[df_forecast["actual_co2e"].isna()]

    # Forecast KPIs
    st.markdown('<div class="sh">Forecast KPIs</div>', unsafe_allow_html=True)
    last_actual   = hist["actual_co2e"].iloc[-1] if not hist.empty else 0
    last_pred     = df_forecast["predicted_co2e"].iloc[-1]
    q_preds       = fut["predicted_co2e"].sum() if not fut.empty else 0
    growth_pct    = ((last_pred - hist["actual_co2e"].iloc[0]) / max(hist["actual_co2e"].iloc[0], 1) * 100) if not hist.empty else 0
    risk          = "High 🔴" if growth_pct > 20 else "Medium 🟡" if growth_pct > 5 else "Low 🟢"

    k1, k2, k3, k4 = st.columns(4, gap="medium")
    for col, label, val, unit in [
        (k1, "Predicted Q. Emissions", f"{q_preds:,.0f}", "kg CO₂e"),
        (k2, "Forecast Growth %",      f"{growth_pct:+.1f}%", "over forecast window"),
        (k3, "Risk Level",             risk, "based on trajectory"),
        (k4, "Latest Prediction",      f"{last_pred:,.1f}", "kg CO₂e / day"),
    ]:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
              <div class="kpi-card-accent"></div>
              <div class="kpi-label">{label}</div>
              <div class="kpi-value" style="font-size:1.6rem;">{val}</div>
              <div class="kpi-unit">{unit}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div style="height:0.25rem;"></div>', unsafe_allow_html=True)

    # Main forecast chart
    st.markdown('<div class="sh">Emission Forecast with Confidence Interval</div>', unsafe_allow_html=True)
    fig = go.Figure()

    # Confidence band (future)
    if not fut.empty:
        fig.add_trace(go.Scatter(
            x=pd.concat([fut["date"], fut["date"].iloc[::-1]]),
            y=pd.concat([fut["upper_bound"], fut["lower_bound"].iloc[::-1]]),
            fill="toself", fillcolor="rgba(34,197,94,0.08)",
            line=dict(color="rgba(0,0,0,0)"), name="Confidence Band", showlegend=True,
            hoverinfo="skip",
        ))

    # Historical actual
    if not hist.empty:
        fig.add_trace(go.Scatter(
            x=hist["date"], y=hist["actual_co2e"],
            mode="lines", name="Actual CO₂e",
            line=dict(color=t["text"], width=2),
            hovertemplate="<b>%{x|%b %d}</b><br>Actual: %{y:,.1f} kg<extra></extra>",
        ))

    # Predicted
    fig.add_trace(go.Scatter(
        x=df_forecast["date"], y=df_forecast["predicted_co2e"],
        mode="lines", name="Predicted CO₂e",
        line=dict(color=GREEN_PRIMARY, width=2.5, dash="dot"),
        hovertemplate="<b>%{x|%b %d}</b><br>Predicted: %{y:,.1f} kg<extra></extra>",
    ))

    # Future upper/lower
    if not fut.empty:
        for col_name, style in [("upper_bound", "dash"), ("lower_bound", "dot")]:
            fig.add_trace(go.Scatter(
                x=fut["date"], y=fut[col_name],
                mode="lines", name=col_name.replace("_", " ").title(),
                line=dict(color="rgba(34,197,94,0.4)", width=1, dash=style),
                hovertemplate=f"<b>%{{x|%b %d}}</b><br>{col_name}: %{{y:,.1f}}<extra></extra>",
            ))

    layout = base_layout("", h=420)
    layout["yaxis"]["title"] = "kg CO₂e"
    layout["legend"]["orientation"] = "h"
    layout["legend"]["y"] = -0.15
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # Side by side: historical bar + residuals
    st.markdown('<div class="sh">Historical vs Predicted · Model Residuals</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        if not hist.empty:
            fig2 = go.Figure()
            fig2.add_trace(go.Bar(
                x=hist["date"], y=hist["actual_co2e"],
                name="Actual", marker_color=f"rgba(34,197,94,0.5)",
                hovertemplate="<b>%{x|%b %d}</b><br>Actual: %{y:,.1f}<extra></extra>",
            ))
            fig2.add_trace(go.Scatter(
                x=hist["date"], y=hist["predicted_co2e"],
                mode="lines", name="Predicted",
                line=dict(color=GREEN_PRIMARY, width=2),
            ))
            layout2 = base_layout("Historical Emissions vs Model Prediction")
            layout2["yaxis"]["title"] = "kg CO₂e"
            fig2.update_layout(**layout2)
            st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

    with c2:
        if not hist.empty:
            residuals = hist["actual_co2e"] - hist["predicted_co2e"]
            fig3 = go.Figure(go.Bar(
                x=hist["date"], y=residuals,
                marker_color=[RED if v > 0 else GREEN_PRIMARY for v in residuals],
                hovertemplate="<b>%{x|%b %d}</b><br>Residual: %{y:,.1f}<extra></extra>",
                name="Residual",
            ))
            layout3 = base_layout("Prediction Residuals (Actual − Predicted)")
            layout3["yaxis"]["title"] = "kg CO₂e"
            layout3["shapes"] = [dict(
                type="line", x0=hist["date"].min(), x1=hist["date"].max(),
                y0=0, y1=0, line=dict(color=t["text_muted"], width=1, dash="dash")
            )]
            fig3.update_layout(**layout3)
            st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})

    _footer()


# ══════════════════════════════════════════════════════════════
# ██████  PAGE 3 — RECOMMENDATIONS
# ══════════════════════════════════════════════════════════════
def page_recommendations():
    t = T()

    st.markdown(f"""
    <div class="hero" style="margin-bottom:1.5rem;">
      <div class="hero-eyebrow">💡 Optimization Engine</div>
      <div class="hero-title">Sustainability Recommendations</div>
      <div class="hero-sub">AI-generated optimization opportunities for cost, carbon and infrastructure efficiency.</div>
      <span class="hero-badge">Backend integration pending</span>
    </div>
    """, unsafe_allow_html=True)

    RECS = {
        "💰 Cost Optimization": [
            ("Reserved Instance Migration", "Move 12 on-demand EC2 instances to 1-year reserved pricing.", "~$8,400 / yr", "HIGH"),
            ("S3 Lifecycle Policies", "Archive 2.1 TB of cold data in us-east-1 to Glacier tier.", "~$1,200 / yr", "MEDIUM"),
            ("Auto-Scaling Rightsizing", "Reduce over-provisioned t3.xlarge fleet in ap-southeast-1.", "~$3,600 / yr", "HIGH"),
        ],
        "🌍 Carbon Reduction": [
            ("Region Migration", "Shift batch workloads from us-east-1 (0.41 kg/kWh) to eu-west-1 (0.23 kg/kWh).", "−340 kg CO₂e / mo", "HIGH"),
            ("Spot Instance Scheduling", "Schedule non-critical ML jobs during low-carbon grid windows.", "−180 kg CO₂e / mo", "MEDIUM"),
            ("Storage Tier Reduction", "Reduce active SSD storage by 800 GB — lower energy draw.", "−55 kg CO₂e / mo", "LOW"),
        ],
        "⚙️ Infrastructure Efficiency": [
            ("CPU Utilization Boost", "14% of VMs running <20% CPU. Consolidate to improve utilization.", "Util +22%", "HIGH"),
            ("Container Migration", "Migrate 6 underused VMs to serverless/container workloads.", "Cost −15%", "MEDIUM"),
            ("Database Consolidation", "Merge 3 dev RDS instances into a shared multi-tenant cluster.", "−$640 / mo", "LOW"),
        ],
        "🗺️ Region Optimization": [
            ("Multi-Region Rebalance", "Shift 30% of eu-central-1 compute to eu-west-1 for lower carbon intensity.", "−210 kg CO₂e / mo", "HIGH"),
            ("Latency-Aware Routing", "Route 40% ap-southeast-1 traffic to ap-northeast-1 (cheaper + greener).", "−$1,100 / mo", "MEDIUM"),
            ("Edge Caching", "Deploy CDN caching layer to reduce origin compute in high-CO₂ regions.", "−120 kg CO₂e / mo", "LOW"),
        ],
    }

    BADGE_COLORS = {"HIGH": RED, "MEDIUM": AMBER, "LOW": GREEN_PRIMARY}

    for section, recs in RECS.items():
        st.markdown(f'<div class="sh">{section}</div>', unsafe_allow_html=True)
        cols = st.columns(3, gap="medium")
        for i, (title, body, saving, priority) in enumerate(recs):
            badge_color = BADGE_COLORS[priority]
            with cols[i]:
                st.markdown(f"""
                <div class="rec-card">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:0.5rem;">
                    <span class="rec-tag">Recommendation</span>
                    <span style="font-size:0.65rem;font-weight:700;color:{badge_color};
                         background:rgba(0,0,0,0.05);border:1px solid {badge_color}30;
                         border-radius:999px;padding:0.1rem 0.55rem;">{priority}</span>
                  </div>
                  <div class="rec-title">{title}</div>
                  <div class="rec-body">{body}</div>
                  <div class="rec-saving">💚 Est. saving: {saving}</div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown('<div style="height:0.25rem;"></div>', unsafe_allow_html=True)

    _footer()


# ══════════════════════════════════════════════════════════════
# ██████  PAGE 4 — GREEN SCORE
# ══════════════════════════════════════════════════════════════
def page_green_score(df_full):
    t = T()

    grade, score = compute_green_score(df_full)
    grade_colors = {"A": GREEN_PRIMARY, "B": "#84cc16", "C": AMBER, "D": "#f97316", "F": RED}
    g_color = grade_colors.get(grade, RED)

    st.markdown(f"""
    <div class="hero" style="margin-bottom:1.5rem;">
      <div class="hero-eyebrow">🏆 Sustainability Score</div>
      <div class="hero-title">Green Score Dashboard</div>
      <div class="hero-sub">Composite sustainability rating across carbon, cost, and resource efficiency.</div>
    </div>
    """, unsafe_allow_html=True)

    # Big score + gauge + breakdown
    col_score, col_gauge, col_breakdown = st.columns([1.2, 1.8, 2], gap="large")

    with col_score:
        st.markdown(f"""
        <div class="card" style="text-align:center; padding:2.5rem 1.5rem;">
          <div style="font-size:0.72rem;color:var(--muted);font-weight:700;letter-spacing:0.1em;
               text-transform:uppercase;margin-bottom:1rem;">Overall Grade</div>
          <div style="font-size:6rem;font-weight:900;line-height:1;color:{g_color};">{grade}</div>
          <div style="font-size:0.85rem;color:var(--muted);margin-top:0.75rem;">{score}/100 composite</div>
          <div style="height:6px;background:var(--card-border);border-radius:999px;margin:1.25rem 0 0.5rem;">
            <div style="height:100%;width:{score}%;background:{g_color};border-radius:999px;transition:width 0.6s;"></div>
          </div>
          <div style="font-size:0.72rem;color:var(--muted);">
            {'Excellent sustainability posture' if grade=='A' else
             'Good — minor improvements needed' if grade=='B' else
             'Average — room for optimization' if grade=='C' else
             'Below average — action required' if grade=='D' else
             'Critical — immediate action needed'}
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_gauge:
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            domain={"x": [0, 1], "y": [0, 1]},
            number={"suffix": "/100", "font": {"size": 32, "color": t["text"], "family": "Plus Jakarta Sans"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": t["text_muted"], "tickfont": {"size": 10}},
                "bar": {"color": g_color, "thickness": 0.25},
                "bgcolor": t["card_bg"],
                "bordercolor": t["card_border"],
                "steps": [
                    {"range": [0, 40],  "color": "rgba(239,68,68,0.12)"},
                    {"range": [40, 55], "color": "rgba(249,115,22,0.10)"},
                    {"range": [55, 70], "color": "rgba(245,158,11,0.10)"},
                    {"range": [70, 85], "color": "rgba(132,204,22,0.10)"},
                    {"range": [85, 100],"color": "rgba(34,197,94,0.12)"},
                ],
                "threshold": {"line": {"color": g_color, "width": 3}, "value": score},
            },
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", height=280,
            margin=dict(l=20, r=20, t=30, b=10),
            font=dict(color=t["text_muted"], family="Plus Jakarta Sans"),
        )
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

    with col_breakdown:
        avg_cpu = df_full["cpu_utilization"].mean()
        util_score = min(avg_cpu / 80 * 100, 100)
        ci = df_full["co2e"].sum() / max(df_full["energy_kwh"].sum(), 1)
        carbon_score = max(0, min(100, (0.7 - ci) / 0.4 * 100))
        cpvm = df_full["cost"].sum() / max(df_full["vm_count"].sum(), 1)
        cost_score = max(0, min(100, 100 - (cpvm - 1) / 4 * 100))

        st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
        for label, val, weight, icon in [
            ("Carbon Efficiency",    carbon_score, "30%", "🌍"),
            ("Resource Utilization", util_score,   "40%", "⚙️"),
            ("Cost Efficiency",      cost_score,   "30%", "💰"),
        ]:
            bar_color = GREEN_PRIMARY if val >= 70 else AMBER if val >= 45 else RED
            st.markdown(f"""
            <div style="margin-bottom:1.1rem;">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem;">
                <span style="font-size:0.82rem;font-weight:600;color:var(--text);">{icon} {label}</span>
                <div style="display:flex;align-items:center;gap:0.6rem;">
                  <span style="font-size:0.68rem;color:var(--muted);">weight {weight}</span>
                  <span style="font-size:0.82rem;font-weight:700;color:{bar_color};">{val:.0f}</span>
                </div>
              </div>
              <div style="height:8px;background:var(--card-border);border-radius:999px;">
                <div style="height:100%;width:{val:.0f}%;background:{bar_color};border-radius:999px;"></div>
              </div>
            </div>
            """, unsafe_allow_html=True)

    # Per-project scores
    st.markdown('<div class="sh" style="margin-top:2rem;">Project Green Scores</div>', unsafe_allow_html=True)
    projects = df_full["project"].unique()
    proj_scores = []
    for p in projects:
        g, s = compute_green_score(df_full[df_full["project"] == p])
        proj_scores.append({"Project": p, "Grade": g, "Score": s})
    proj_df = pd.DataFrame(proj_scores).sort_values("Score", ascending=False)

    fig_proj = go.Figure(go.Bar(
        x=proj_df["Project"], y=proj_df["Score"],
        text=[f"{g} · {s}" for g, s in zip(proj_df["Grade"], proj_df["Score"])],
        textposition="outside",
        marker=dict(
            color=proj_df["Score"],
            colorscale=[[0, RED], [0.4, AMBER], [0.7, "#84cc16"], [1, GREEN_PRIMARY]],
            showscale=False,
        ),
        hovertemplate="<b>%{x}</b><br>Score: %{y}<extra></extra>",
    ))
    layout = base_layout("", h=320)
    layout["yaxis"]["range"] = [0, 110]
    layout["yaxis"]["title"] = "Score (0–100)"
    fig_proj.update_layout(**layout)
    st.plotly_chart(fig_proj, use_container_width=True, config={"displayModeBar": False})

    _footer()


# ══════════════════════════════════════════════════════════════
# ██████  PAGE 5 — WHAT-IF SIMULATOR
# ══════════════════════════════════════════════════════════════
def page_whatif(df_full):
    t = T()

    st.markdown(f"""
    <div class="hero" style="margin-bottom:1.5rem;">
      <div class="hero-eyebrow">🔮 Scenario Planning</div>
      <div class="hero-title">What-If Simulator</div>
      <div class="hero-sub">Model the carbon and cost impact of infrastructure changes before committing.</div>
      <span class="hero-badge">Logic integration pending — layout ready</span>
    </div>
    """, unsafe_allow_html=True)

    col_inputs, col_results = st.columns([1.4, 1], gap="large")

    with col_inputs:
        st.markdown('<div class="sh">Simulation Parameters</div>', unsafe_allow_html=True)

        region = st.selectbox(
            "🗺️ Target Region",
            ["us-east-1", "us-west-2", "eu-west-1", "ap-southeast-1", "eu-central-1", "ap-northeast-1"],
            help="Carbon intensity varies by region",
        )
        region_ci = {"us-east-1": 0.41, "us-west-2": 0.35, "eu-west-1": 0.23,
                     "ap-southeast-1": 0.44, "eu-central-1": 0.33, "ap-northeast-1": 0.38}
        ci = region_ci.get(region, 0.40)

        st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
        vm_count   = st.slider("🖥️ VM Count",       min_value=1,   max_value=200, value=50,   step=1)
        storage_gb = st.slider("💾 Storage (GB)",   min_value=100, max_value=10000, value=2000, step=100)
        compute_pct= st.slider("⚙️ Compute Utilization %", min_value=10, max_value=100, value=60, step=5)
        hours_day  = st.slider("⏱️ Active Hours / Day", min_value=1, max_value=24, value=16, step=1)

        st.markdown(f"""
        <div style="background:{GREEN_BG_SOFT};border:1px solid rgba(34,197,94,0.2);border-radius:10px;
             padding:0.9rem 1.1rem;margin-top:1rem;">
          <div style="font-size:0.72rem;font-weight:700;color:{GREEN_PRIMARY};text-transform:uppercase;
               letter-spacing:0.08em;margin-bottom:0.4rem;">Region Carbon Intensity</div>
          <div style="font-size:1.1rem;font-weight:700;color:var(--text);">{ci} kg CO₂e / kWh</div>
          <div style="font-size:0.72rem;color:var(--muted);margin-top:0.2rem;">
            {'🟢 Low carbon region' if ci < 0.30 else '🟡 Medium carbon region' if ci < 0.40 else '🔴 High carbon region'}
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_results:
        st.markdown('<div class="sh">Projected Impact</div>', unsafe_allow_html=True)

        # Simple simulation formulas (placeholder — backend will replace)
        energy_kwh  = vm_count * (compute_pct / 100) * hours_day * 0.15 + storage_gb * 0.0001 * 24
        co2e_day    = energy_kwh * ci
        cost_day    = vm_count * 0.12 * hours_day + storage_gb * 0.00003 * 24
        co2e_mo     = co2e_day * 30
        cost_mo     = cost_day * 30

        baseline_ci  = 0.41
        baseline_co2 = energy_kwh * baseline_ci * 30
        savings_co2  = baseline_co2 - co2e_mo

        for label, val, unit, color in [
            ("Projected Monthly Cost",    f"${cost_mo:,.0f}",  "USD / month",      t["text"]),
            ("Projected Monthly CO₂e",    f"{co2e_mo:,.0f}",   "kg CO₂e / month",  RED if co2e_mo > 5000 else AMBER if co2e_mo > 2000 else GREEN_PRIMARY),
            ("Potential CO₂e Savings",    f"{savings_co2:+,.0f}", "kg vs us-east-1 baseline", GREEN_PRIMARY if savings_co2 > 0 else RED),
        ]:
            st.markdown(f"""
            <div class="sim-card" style="margin-bottom:0.75rem;">
              <div class="sim-label">{label}</div>
              <div class="sim-value" style="color:{color};">{val}</div>
              <div class="sim-unit">{unit}</div>
            </div>
            """, unsafe_allow_html=True)

        # Mini bar chart
        st.markdown('<div style="height:0.5rem;"></div>', unsafe_allow_html=True)
        regions_all = list(region_ci.keys())
        cos_all = [vm_count * (compute_pct/100) * hours_day * 0.15 * region_ci[r] * 30 for r in regions_all]
        fig_sim = go.Figure(go.Bar(
            x=regions_all, y=cos_all,
            marker_color=[GREEN_PRIMARY if r == region else t["card_border"] for r in regions_all],
            text=[f"{v:,.0f}" for v in cos_all],
            textposition="outside",
            textfont=dict(size=9, color=t["text_muted"]),
            hovertemplate="<b>%{x}</b><br>CO₂e: %{y:,.0f} kg/mo<extra></extra>",
        ))
        layout_sim = base_layout("Monthly CO₂e by Region (same config)", h=260)
        layout_sim["yaxis"]["title"] = "kg CO₂e / mo"
        fig_sim.update_layout(**layout_sim)
        st.plotly_chart(fig_sim, use_container_width=True, config={"displayModeBar": False})

    _footer()


# ══════════════════════════════════════════════════════════════
# ██████  PAGE 6 — AI ASSISTANT
# ══════════════════════════════════════════════════════════════
def page_ai_assistant():
    t = T()

    st.markdown(f"""
    <div class="hero" style="margin-bottom:1.5rem;">
      <div class="hero-eyebrow">🤖 AI Assistant</div>
      <div class="hero-title">GreenOps AI Assistant</div>
      <div class="hero-sub">Ask questions about your cloud sustainability, costs, and emissions. Powered by your team's LLM integration.</div>
      <span class="hero-badge">Frontend only — Gemini / OpenAI integration pending</span>
    </div>
    """, unsafe_allow_html=True)

    col_chat, col_side = st.columns([2.2, 1], gap="large")

    with col_side:
        st.markdown('<div class="sh">Suggested Prompts</div>', unsafe_allow_html=True)
        prompts = [
            "Why is my Green Score low?",
            "How can I reduce emissions?",
            "Which region is most sustainable?",
            "What caused forecast growth?",
            "Show me cost optimization tips",
            "Compare AWS vs Azure carbon footprint",
        ]
        for p in prompts:
            if st.button(p, key=f"prompt_{p}", use_container_width=True):
                st.session_state.chat_history.append({"role": "user", "content": p})
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": f"🔌 Backend not yet connected. Your question: *\"{p}\"* — once integrated with Gemini/OpenAI, a response will appear here.",
                })
                st.rerun()

        st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="card" style="padding:1rem 1.1rem;">
          <div style="font-size:0.72rem;font-weight:700;color:var(--muted);text-transform:uppercase;
               letter-spacing:0.08em;margin-bottom:0.75rem;">Integration Status</div>
          <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.4rem;">
            <div style="width:8px;height:8px;border-radius:50%;background:#94a3b8;"></div>
            <span style="font-size:0.78rem;color:var(--muted);">Gemini Pro</span>
            <span style="margin-left:auto;font-size:0.68rem;color:#94a3b8;">Pending</span>
          </div>
          <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.4rem;">
            <div style="width:8px;height:8px;border-radius:50%;background:#94a3b8;"></div>
            <span style="font-size:0.78rem;color:var(--muted);">OpenAI GPT-4</span>
            <span style="margin-left:auto;font-size:0.68rem;color:#94a3b8;">Pending</span>
          </div>
          <div style="display:flex;align-items:center;gap:0.5rem;">
            <div style="width:8px;height:8px;border-radius:50%;background:{GREEN_PRIMARY};"></div>
            <span style="font-size:0.78rem;color:var(--muted);">Chat UI</span>
            <span style="margin-left:auto;font-size:0.68rem;color:{GREEN_PRIMARY};">Ready</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col_chat:
        # Chat window
        chat_container = st.container()
        with chat_container:
            st.markdown(f"""
            <div style="background:var(--card-bg);border:1px solid var(--card-border);
                 border-radius:14px;padding:1.25rem;min-height:420px;max-height:480px;
                 overflow-y:auto;margin-bottom:1rem;">
            """, unsafe_allow_html=True)

            if not st.session_state.chat_history:
                st.markdown(f"""
                <div style="text-align:center;padding:3rem 2rem;color:var(--muted);">
                  <div style="font-size:2.5rem;margin-bottom:0.75rem;">🌿</div>
                  <div style="font-size:1rem;font-weight:600;margin-bottom:0.4rem;color:var(--text);">
                    GreenOps AI Assistant
                  </div>
                  <div style="font-size:0.82rem;line-height:1.6;">
                    Ask me about your cloud carbon footprint,<br>cost optimizations, or sustainability score.
                  </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                for msg in st.session_state.chat_history:
                    if msg["role"] == "user":
                        st.markdown(f"""
                        <div style="display:flex;justify-content:flex-end;margin:0.4rem 0;">
                          <div class="chat-bubble-user">{msg['content']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div style="display:flex;justify-content:flex-start;margin:0.4rem 0;gap:0.6rem;align-items:flex-start;">
                          <div style="width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,{GREEN_PRIMARY},{GREEN_DARKER});
                               display:flex;align-items:center;justify-content:center;font-size:0.75rem;flex-shrink:0;">🌿</div>
                          <div class="chat-bubble-ai">{msg['content']}</div>
                        </div>
                        """, unsafe_allow_html=True)

            st.markdown("</div>", unsafe_allow_html=True)

        # Input row
        input_col, btn_col = st.columns([5, 1], gap="small")
        with input_col:
            user_input = st.text_input(
                "Message",
                placeholder="Ask about your cloud sustainability...",
                label_visibility="collapsed",
                key="chat_input",
            )
        with btn_col:
            send = st.button("Send →", use_container_width=True, type="primary")

        if send and user_input.strip():
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": "🔌 Backend not yet connected. Once your team integrates the LLM endpoint, responses will appear here automatically.",
            })
            st.rerun()

        if st.button("🗑 Clear conversation", key="clear_chat"):
            st.session_state.chat_history = []
            st.rerun()

    _footer()


# ══════════════════════════════════════════════════════════════
# SHARED CHART FUNCTIONS (reused from v1, updated theme)
# ══════════════════════════════════════════════════════════════
def _render_kpis(df, df_full):
    if df.empty:
        st.warning("No data available.")
        return

    total_co2e   = df["co2e"].sum()
    total_cost   = df["cost"].sum()
    total_energy = df["energy_kwh"].sum()
    ci = total_co2e / total_energy if total_energy > 0 else 0

    max_date  = df["date"].max()
    prev_end  = max_date - pd.offsets.MonthBegin(1)
    prev_start= prev_end - pd.offsets.MonthBegin(1)
    df_prev   = df_full[(df_full["date"] >= prev_start) & (df_full["date"] < prev_end)]
    prev_co2e = df_prev["co2e"].sum() if not df_prev.empty else total_co2e
    prev_cost = df_prev["cost"].sum() if not df_prev.empty else total_cost

    d_co2 = ((total_co2e - prev_co2e) / prev_co2e * 100) if prev_co2e else 0
    d_cost= ((total_cost - prev_cost) / prev_cost * 100) if prev_cost else 0
    grade, score = compute_green_score(df)

    def delta(pct, invert=False):
        arrow = "↑" if pct >= 0 else "↓"
        bad = (pct >= 0 and invert) or (pct < 0 and not invert)
        css = "kpi-delta-neg" if bad else "kpi-delta-pos"
        return f'<span class="{css}">{arrow} {abs(pct):.1f}% vs prev month</span>'

    grade_colors = {"A": GREEN_PRIMARY, "B": "#84cc16", "C": AMBER, "D": "#f97316", "F": RED}
    g_color = grade_colors.get(grade, RED)

    c1, c2, c3, c4 = st.columns(4, gap="medium")
    cards = [
        (c1, "🌍 Total Carbon Emissions", f"{total_co2e:,.0f}", "kg CO₂e", delta(d_co2, invert=True)),
        (c2, "💰 Cloud Spend",            f"${total_cost:,.0f}", "USD",     delta(d_cost, invert=True)),
        (c3, "⚡ Carbon Intensity",       f"{ci:.3f}", "kg CO₂e / kWh",     f'<span style="color:var(--muted);font-size:0.75rem;">Lower is better</span>'),
        (c4, "🏆 Overall Green Score",    f'<span style="color:{g_color};font-size:2rem;font-weight:900;">{grade}</span>',
             f"Score: {score}/100", f'<span style="color:var(--muted);font-size:0.72rem;">CPU 40% · Carbon 30% · Cost 30%</span>'),
    ]
    for col, label, value, unit, extra in cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
              <div class="kpi-card-accent"></div>
              <div class="kpi-label">{label}</div>
              <div class="kpi-value">{value}</div>
              <div class="kpi-unit">{unit}</div>
              {extra}
            </div>
            """, unsafe_allow_html=True)


def _chart_carbon_trend(df):
    if df.empty: return go.Figure()
    t = T()
    daily = df.groupby("date")["co2e"].sum().reset_index()
    fig = go.Figure(go.Scatter(
        x=daily["date"], y=daily["co2e"],
        mode="lines", line=dict(color=GREEN_PRIMARY, width=2, shape="spline"),
        fill="tozeroy", fillcolor="rgba(34,197,94,0.07)",
        hovertemplate="<b>%{x|%b %d}</b><br>CO₂e: %{y:,.1f} kg<extra></extra>",
        name="CO₂e",
    ))
    l = base_layout("Carbon Emissions Trend")
    l["yaxis"]["title"] = "kg CO₂e"
    fig.update_layout(**l)
    return fig

def _chart_cost_trend(df):
    if df.empty: return go.Figure()
    t = T()
    daily = df.groupby(["date","provider"])["cost"].sum().reset_index()
    cmap = {"AWS": BLUE, "Azure": CYAN}
    fig = go.Figure()
    for prov in daily["provider"].unique():
        d = daily[daily["provider"]==prov]
        fig.add_trace(go.Scatter(
            x=d["date"], y=d["cost"], mode="lines", name=prov,
            line=dict(color=cmap.get(prov, GREEN_PRIMARY), width=2, shape="spline"),
            hovertemplate=f"<b>{prov}</b> %{{x|%b %d}}<br>$%{{y:,.0f}}<extra></extra>",
        ))
    l = base_layout("Cloud Cost Trend")
    l["yaxis"]["title"] = "USD"
    fig.update_layout(**l)
    return fig

def _chart_carbon_by_region(df):
    if df.empty: return go.Figure()
    rd = df.groupby("region")["co2e"].sum().sort_values(ascending=False).reset_index()
    fig = go.Figure(go.Bar(
        x=rd["region"], y=rd["co2e"],
        marker=dict(color=rd["co2e"], colorscale=[[0,"#14532d"],[0.5,GREEN_DARK],[1,GREEN_PRIMARY]], showscale=False),
        text=rd["co2e"].apply(lambda x: f"{x:,.0f}"), textposition="outside",
        textfont=dict(size=10, color=T()["text_muted"]),
        hovertemplate="<b>%{x}</b><br>CO₂e: %{y:,.1f} kg<extra></extra>",
    ))
    l = base_layout("Carbon Emissions by Region")
    l["yaxis"]["title"] = "kg CO₂e"
    fig.update_layout(**l)
    return fig

def _chart_cost_pie(df):
    if df.empty: return go.Figure()
    sd = df.groupby("service")["cost"].sum().reset_index()
    fig = go.Figure(go.Pie(
        labels=sd["service"], values=sd["cost"], hole=0.55,
        marker=dict(colors=CHART_PALETTE, line=dict(color=T()["bg"], width=2)),
        textinfo="label+percent", textfont=dict(size=11),
        hovertemplate="<b>%{label}</b><br>$%{value:,.0f}<br>%{percent}<extra></extra>",
    ))
    l = base_layout("Cloud Cost Distribution", h=340)
    l.pop("xaxis", None); l.pop("yaxis", None)
    fig.update_layout(**l)
    return fig

def _chart_project_rank(df):
    if df.empty: return go.Figure()
    proj = df.groupby("project")["co2e"].sum().sort_values().reset_index()
    fig = go.Figure(go.Bar(
        y=proj["project"], x=proj["co2e"], orientation="h",
        marker=dict(color=proj["co2e"],
                    colorscale=[[0,GREEN_PRIMARY],[0.5,AMBER],[1,RED]], showscale=False),
        text=proj["co2e"].apply(lambda x: f"{x:,.0f} kg"), textposition="outside",
        textfont=dict(size=10, color=T()["text_muted"]),
        hovertemplate="<b>%{y}</b><br>CO₂e: %{x:,.1f} kg<extra></extra>",
    ))
    l = base_layout("Project Sustainability Ranking")
    l["xaxis"]["title"] = "kg CO₂e (lower = more sustainable)"
    l["yaxis"]["autorange"] = "reversed"
    fig.update_layout(**l)
    return fig

def _chart_provider_cmp(df):
    if df.empty: return go.Figure()
    pv = df.groupby("provider").agg(cost=("cost","sum"), co2e=("co2e","sum")).reset_index()
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=pv["provider"], y=pv["cost"], name="Cost (USD)",
                         marker_color=BLUE, hovertemplate="<b>%{x}</b><br>$%{y:,.0f}<extra></extra>"), secondary_y=False)
    fig.add_trace(go.Bar(x=pv["provider"], y=pv["co2e"], name="CO₂e (kg)",
                         marker_color=GREEN_PRIMARY, hovertemplate="<b>%{x}</b><br>%{y:,.1f} kg<extra></extra>"), secondary_y=True)
    l = base_layout("Provider Comparison")
    l["barmode"] = "group"
    l["yaxis"]["title"] = "Cost (USD)"
    l["yaxis2"] = dict(title="CO₂e (kg)", overlaying="y", side="right",
                       gridcolor="rgba(0,0,0,0)", showgrid=False)
    fig.update_layout(**l)
    return fig

def _render_insights(df):
    if df.empty: return
    hi_region  = df.groupby("region")["co2e"].sum().idxmax()
    hi_proj    = df.groupby("project")["cost"].sum().idxmax()
    eff_proj   = df.groupby("project")["cpu_utilization"].mean().idxmax()
    lo_proj    = df.groupby("project")["co2e"].sum().idxmax()
    wasted_pct = df[df["cpu_utilization"]<30]["energy_kwh"].sum() / max(df["energy_kwh"].sum(),1) * 100
    items = [
        ("🌍 Highest Carbon Region",       hi_region,   GREEN_PRIMARY),
        ("💸 Highest Cost Project",         hi_proj,     BLUE),
        ("🏆 Most Efficient Project",       eff_proj,    CYAN),
        ("⚠️ Needs Attention",              lo_proj,     AMBER),
        ("💡 Optimization Opportunity",    f"{wasted_pct:.1f}% wasted on low-CPU VMs", PURPLE),
    ]
    cols = st.columns(5, gap="medium")
    for col, (label, val, color) in zip(cols, items):
        with col:
            st.markdown(f"""
            <div class="insight-card" style="border-left-color:{color};">
              <div class="insight-label">{label}</div>
              <div class="insight-value">{val}</div>
            </div>
            """, unsafe_allow_html=True)

def _render_alerts(df):
    if df.empty: return
    alerts = []
    avg_co2e = df["co2e"].mean()
    if df["co2e"].max() > avg_co2e * 3:
        top_r = df.groupby("region")["co2e"].sum().idxmax()
        alerts.append(("high","🔴 High Carbon Emission Detected",
                        f"Region <b>{top_r}</b> is contributing disproportionately to total CO₂e. Consider migrating workloads."))
    low_util = df[df["cpu_utilization"] < 25]
    if len(low_util) > 0:
        pct = len(low_util)/len(df)*100
        alerts.append(("med","⚠️ Underutilized Infrastructure",
                        f"<b>{pct:.1f}%</b> of compute instances running below 25% CPU. Rightsizing could reduce costs and emissions."))
    if df["storage_gb"].mean() > 1500:
        alerts.append(("med","💾 Excessive Storage Usage",
                        f"Average storage is <b>{df['storage_gb'].mean():,.0f} GB</b>. Audit cold-storage tiers and apply lifecycle policies."))
    ri = df.groupby("region").apply(lambda g: g["co2e"].sum()/max(g["energy_kwh"].sum(),1))
    wr = ri.idxmax(); wv = ri.max()
    if wv > 0.55:
        alerts.append(("high","⚡ Region with High Carbon Intensity",
                        f"<b>{wr}</b> has carbon intensity <b>{wv:.3f} kg CO₂e/kWh</b>. Shift batch workloads to cleaner regions."))
    _, score = compute_green_score(df)
    if score < 50:
        alerts.append(("high","🌍 Critical: Green Score Below Threshold",
                        f"Overall Green Score is <b>{score:.1f}/100</b>. Immediate optimization required."))
    if not alerts:
        alerts.append(("low","✅ All Clear","All sustainability metrics are within acceptable thresholds."))

    cols = st.columns(min(len(alerts), 3), gap="medium")
    for i, (level, title, body) in enumerate(alerts):
        with cols[i % 3]:
            css = {"high":"alert-high","med":"alert-med","low":"alert-low"}.get(level,"alert-low")
            st.markdown(f"""
            <div class="alert-card {css}">
              <div class="alert-title">{title}</div>
              <div class="alert-body">{body}</div>
            </div>
            """, unsafe_allow_html=True)

def _footer():
    st.markdown("""
    <div class="footer">
      <div style="font-size:1rem;font-weight:800;color:#22c55e;">🌿 GreenOps AI</div>
      <div style="font-size:0.78rem;color:var(--muted);margin-top:0.25rem;">Built for Xebia Sustainability Hackathon</div>
      <div style="display:flex;justify-content:center;gap:0.75rem;flex-wrap:wrap;margin-top:0.9rem;">
        <span style="background:rgba(34,197,94,0.08);border:1px solid rgba(34,197,94,0.2);border-radius:999px;
              padding:0.2rem 0.85rem;font-size:0.68rem;font-weight:600;color:#22c55e;">🌍 Real-Time Carbon Monitoring</span>
        <span style="background:rgba(34,197,94,0.08);border:1px solid rgba(34,197,94,0.2);border-radius:999px;
              padding:0.2rem 0.85rem;font-size:0.68rem;font-weight:600;color:#22c55e;">🤖 AI Forecasting</span>
        <span style="background:rgba(34,197,94,0.08);border:1px solid rgba(34,197,94,0.2);border-radius:999px;
              padding:0.2rem 0.85rem;font-size:0.68rem;font-weight:600;color:#22c55e;">🏆 Green Score Analysis</span>
        <span style="background:rgba(34,197,94,0.08);border:1px solid rgba(34,197,94,0.2);border-radius:999px;
              padding:0.2rem 0.85rem;font-size:0.68rem;font-weight:600;color:#22c55e;">💰 Cloud Cost Optimization</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# MAIN ROUTER
# ══════════════════════════════════════════════════════════════
def main():
    inject_css()

    # Load data
    df_full    = load_usage("data/cloud_usage.csv")
    df_forecast= load_forecast("data/forecast_output.csv")

    # Sidebar navigation
    render_sidebar()

    # Horizontal nav pills (top of content)
    render_hnav()

    # Route to page
    page = st.session_state.page
    if page == "Dashboard":
        page_dashboard(df_full)
    elif page == "Forecast & Prediction":
        page_forecast(df_forecast)
    elif page == "Recommendations":
        page_recommendations()
    elif page == "Green Score":
        page_green_score(df_full)
    elif page == "What-If Simulator":
        page_whatif(df_full)
    elif page == "AI Assistant":
        page_ai_assistant()

if __name__ == "__main__":
    main()
