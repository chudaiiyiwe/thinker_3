import streamlit as st
import time
import os

from oracle import (
    TelemetrySnapshot,
    ColdObserver,
    generate_fate_chart_svg,
    generate_truth_report,
    COLD_OBSERVER_SYSTEM_PROMPT,
)

# ┌──────────────────────────────────────────────────────────────┐
# │  LIFE OBSERVATORY TERMINAL — Brutalist CRT Telemetry Console │
# │  UNIT/D-01 | REV 3.0 | SECURE_CHANNEL | DEEPSEEK-R4 ACTIVE  │
# └──────────────────────────────────────────────────────────────┘

st.set_page_config(
    page_title="LIFE OBSERVATORY TERMINAL",
    page_icon="+",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items=None,
)

# ═══════════════════════════════════════════════════════════════
# SESSION STATE INIT
# ═══════════════════════════════════════════════════════════════

if "observer" not in st.session_state:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "")
    st.session_state.observer = ColdObserver(api_key=api_key)

if "telemetry" not in st.session_state:
    st.session_state.telemetry = TelemetrySnapshot(
        agency_index=0.8471,
        perception_depth=0.9233,
        decision_latency=0.6712,
        truth_alignment=0.9815,
        entropy_tolerance=0.5638,
        causal_bandwidth=0.7924,
    )

if "user_age" not in st.session_state:
    st.session_state.user_age = 18

if "observation_result" not in st.session_state:
    st.session_state.observation_result = None

if "last_action" not in st.session_state:
    st.session_state.last_action = None

if "show_fate_chart" not in st.session_state:
    st.session_state.show_fate_chart = False

if "show_truth_report" not in st.session_state:
    st.session_state.show_truth_report = False

# ═══════════════════════════════════════════════════════════════
# CALLBACKS
# ═══════════════════════════════════════════════════════════════

def on_deep_read():
    """深度阅读 — 提升认知带宽，降低注意力阈值"""
    t = st.session_state.telemetry
    st.session_state.telemetry = TelemetrySnapshot(
        agency_index=min(1.0, t.agency_index + 0.03),
        perception_depth=min(1.0, t.perception_depth + 0.04),
        decision_latency=max(0.0, t.decision_latency - 0.05),
        truth_alignment=min(1.0, t.truth_alignment + 0.02),
        entropy_tolerance=max(0.0, t.entropy_tolerance - 0.06),
        causal_bandwidth=min(1.0, t.causal_bandwidth + 0.05),
    )
    st.session_state.last_action = "deep_read"
    st.session_state.show_fate_chart = False
    st.session_state.show_truth_report = False

def on_drift():
    """随波逐流 — 降低认知带宽，提升注意力阈值（被算法收割）"""
    t = st.session_state.telemetry
    st.session_state.telemetry = TelemetrySnapshot(
        agency_index=max(0.0, t.agency_index - 0.05),
        perception_depth=max(0.0, t.perception_depth - 0.04),
        decision_latency=min(1.0, t.decision_latency + 0.06),
        truth_alignment=max(0.0, t.truth_alignment - 0.03),
        entropy_tolerance=min(1.0, t.entropy_tolerance + 0.07),
        causal_bandwidth=max(0.0, t.causal_bandwidth - 0.06),
    )
    st.session_state.last_action = "drift"
    st.session_state.show_fate_chart = False
    st.session_state.show_truth_report = False

def on_observe():
    """执行冷峻观测"""
    observer = st.session_state.observer
    telemetry = st.session_state.telemetry
    user_age = st.session_state.user_age
    st.session_state.observation_result = observer.observe(telemetry, user_age)
    st.session_state.show_fate_chart = True

def on_generate_report():
    """生成真相报告"""
    st.session_state.show_truth_report = True

# ═══════════════════════════════════════════════════════════════
# CRT BRUTALIST CSS INJECTION
# ═══════════════════════════════════════════════════════════════

st.markdown("""
<style>
/* ============================================================
   GLOBAL RESET — VOID BLACK SUBSTRATE
   ============================================================ */

/* Nuke Streamlit's default chrome */
#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"],
.stApp [data-testid="stSidebar"], [data-testid="stSidebarNav"],
.st-emotion-cache-0, .st-emotion-cache-1dp5vir,
[data-testid="baseButton-header"], [data-testid="baseButton-headerNoPadding"],
[data-testid="stHeader"] {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    width: 0 !important;
    position: absolute !important;
    pointer-events: none !important;
}

.stApp {
    background: #000000 !important;
    margin: 0 !important;
    padding: 0 !important;
}

.stMain, .stMainBlock, [data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"], section.main,
div.block-container {
    background: #000000 !important;
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}

* {
    font-family: "JetBrains Mono", "IBM Plex Mono", "Courier New", "Consolas",
                 "SF Mono", "Fira Code", monospace !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    text-shadow: none !important;
}

/* ============================================================
   CRT SCANLINE OVERLAY
   ============================================================ */

body::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 99999;
    pointer-events: none;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(0, 0, 0, 0.18) 2px,
        rgba(0, 0, 0, 0.18) 4px
    );
}

.stApp::after {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 99998;
    pointer-events: none;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(0, 0, 0, 0.18) 2px,
        rgba(0, 0, 0, 0.18) 4px
    );
}

/* ============================================================
   CRT NOISE / STATIC OVERLAY
   ============================================================ */

body::after {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 99997;
    pointer-events: none;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.04'/%3E%3C/svg%3E");
    background-repeat: repeat;
    opacity: 0.6;
}

/* ============================================================
   SCREEN VIGNETTE — CRT curvature falloff
   ============================================================ */

.stMain::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 99996;
    pointer-events: none;
    background: radial-gradient(
        ellipse at center,
        transparent 60%,
        rgba(0, 0, 0, 0.5) 100%
    );
}

/* ============================================================
   PHOSPHOR FLICKER ANIMATION
   ============================================================ */

@keyframes phosphorFlicker {
    0%   { opacity: 0.97; }
    5%   { opacity: 1.00; }
    10%  { opacity: 0.98; }
    15%  { opacity: 1.00; }
    20%  { opacity: 0.97; }
    50%  { opacity: 0.99; }
    80%  { opacity: 1.00; }
    85%  { opacity: 0.96; }
    90%  { opacity: 1.00; }
    95%  { opacity: 0.98; }
    100% { opacity: 1.00; }
}

@keyframes cursorBlink {
    0%, 100% { opacity: 1; }
    50%      { opacity: 0; }
}

@keyframes subtleFlicker {
    0%   { opacity: 0.98; }
    50%  { opacity: 1.00; }
    100% { opacity: 0.98; }
}

/* ============================================================
   DYNAMIC CONTRAST — 动态对比度系统
   ============================================================ */

/* 红色脉冲 — 当用户徘徊在随波逐流选项时 */
@keyframes redPulse {
    0%   { box-shadow: 0 0 0px rgba(255, 42, 42, 0); }
    30%  { box-shadow: 0 0 20px rgba(255, 42, 42, 0.15), 0 0 60px rgba(255, 42, 42, 0.05); }
    60%  { box-shadow: 0 0 35px rgba(255, 42, 42, 0.25), 0 0 80px rgba(255, 42, 42, 0.08); }
    100% { box-shadow: 0 0 0px rgba(255, 42, 42, 0); }
}

@keyframes redPulseBg {
    0%   { background: rgba(255, 42, 42, 0.0); }
    30%  { background: rgba(255, 42, 42, 0.03); }
    60%  { background: rgba(255, 42, 42, 0.06); }
    100% { background: rgba(255, 42, 42, 0.0); }
}

@keyframes redBorderPulse {
    0%   { border-color: rgba(255, 42, 42, 0.3); }
    30%  { border-color: rgba(255, 42, 42, 0.7); }
    60%  { border-color: rgba(255, 42, 42, 1.0); }
    100% { border-color: rgba(255, 42, 42, 0.3); }
}

/* 亮度增强 — 深度阅读选择时模拟认知开悟 */
@keyframes enlightenGlow {
    0%   { text-shadow: 0 0 0px rgba(0, 255, 0, 0); }
    50%  { text-shadow: 0 0 15px rgba(0, 255, 0, 0.4), 0 0 30px rgba(0, 255, 0, 0.1); }
    100% { text-shadow: 0 0 0px rgba(0, 255, 0, 0); }
}

@keyframes brightnessBoost {
    0%   { filter: brightness(1); }
    50%  { filter: brightness(1.5); }
    100% { filter: brightness(1); }
}

/* 随波逐流按钮 — 红色脉冲系统 */
.drift-btn-wrapper {
    position: relative;
}

.drift-btn-wrapper:hover ~ .drift-warning-overlay,
.drift-btn-wrapper:has(+ .drift-warning-overlay) {
    /* Handled via parent hover */
}

.drift-btn {
    border: 1px solid rgba(255, 42, 42, 0.4) !important;
    color: rgba(255, 42, 42, 0.9) !important;
}

.drift-btn:hover {
    border-color: #FF2A2A !important;
    color: #FF2A2A !important;
    animation: redPulse 2s ease-in-out infinite,
               redPulseBg 2s ease-in-out infinite;
}

.drift-btn:active {
    background: #FF2A2A !important;
    color: #000000 !important;
}

/* 深度阅读按钮 — 亮度增强系统 */
.deepread-btn {
    border: 1px solid #00FF00 !important;
    color: #00FF00 !important;
}

.deepread-btn:hover {
    border-color: #4AF626 !important;
    color: #4AF626 !important;
    animation: enlightenGlow 1.5s ease-in-out infinite;
}

.deepread-btn:active {
    background: #00FF00 !important;
    color: #000000 !important;
    animation: brightnessBoost 0.3s ease-out;
}

/* 观测按钮 */
.observe-btn {
    border: 1px solid #00FF00 !important;
    color: #00FF00 !important;
    min-width: 280px !important;
}

.observe-btn:hover {
    border-color: #4AF626 !important;
    border-width: 2px !important;
}

.observe-btn:active {
    background: #00FF00 !important;
    color: #000000 !important;
}

/* ============================================================
   MICRO-INTERACTION — 终端确认点击反馈
   ============================================================ */

@keyframes phosphorBurn {
    0%   { box-shadow: inset 0 0 30px rgba(0, 255, 0, 0.8); }
    30%  { box-shadow: inset 0 0 60px rgba(0, 255, 0, 1.0); }
    100% { box-shadow: inset 0 0 0px rgba(0, 255, 0, 0); }
}

@keyframes terminalConfirm {
    0%   { border-color: #00FF00; background: rgba(0, 255, 0, 0.0); }
    40%  { border-color: #4AF626; background: rgba(0, 255, 0, 0.08); }
    100% { border-color: #00FF00; background: rgba(0, 255, 0, 0.0); }
}

.terminal-click-feedback {
    animation: terminalConfirm 0.3s ease-out;
}

/* 全局点击音效感 — 所有按钮 active 状态的磷光烧屏 */
button:active::after,
.decision-btn:active::after {
    content: "";
    position: absolute;
    inset: 0;
    animation: phosphorBurn 0.25s ease-out;
    pointer-events: none;
}

/* ============================================================
   SEMANTIC COMPONENT: Causal-Container
   900px max-width, 2px phosphor border, ASCII corners
   ============================================================ */

.causal-container {
    max-width: 900px;
    margin: 2rem auto;
    padding: 2rem;
    border: 2px solid #00FF00;
    background: #000000;
    position: relative;
}

.causal-container::before {
    content: "╔══════════════════════════╗";
    position: absolute;
    top: -0.95rem;
    left: 1.5rem;
    color: #00FF00;
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    white-space: pre;
    background: #000000;
    padding: 0 0.5rem;
}

.causal-container::after {
    content: "╚══════════════════════════╝";
    position: absolute;
    bottom: -0.95rem;
    right: 1.5rem;
    color: #00FF00;
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    white-space: pre;
    background: #000000;
    padding: 0 0.5rem;
}

.causal-container .container-header {
    color: #4AF626;
    font-size: 0.75rem;
    letter-spacing: 0.15em;
    margin-bottom: 1.5rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px dashed #00FF00;
}

/* ============================================================
   SEMANTIC COMPONENT: Truth-Output-Block
   High-contrast judgment display area with typewriter text
   ============================================================ */

.truth-output-block {
    border-left: 3px solid #00FF00;
    padding: 1.5rem 1.5rem 1.5rem 2rem;
    margin: 1.5rem 0;
    background: rgba(0, 255, 0, 0.03);
    color: #00FF00;
    font-size: 1.1rem;
    letter-spacing: 0.08em;
    line-height: 1.8;
    min-height: 3rem;
}

.truth-output-block .prefix {
    color: #4AF626;
    font-weight: bold;
}

.cursor-blink {
    animation: cursorBlink 1s step-end infinite;
    color: #00FF00;
    font-weight: bold;
}

/* ============================================================
   SEMANTIC COMPONENT: Decision-Button-Group
   Minimal 1px phosphor border buttons, no fill, no radius
   ============================================================ */

.decision-button-group {
    display: flex;
    gap: 1.5rem;
    margin: 2rem 0;
    justify-content: flex-start;
    flex-wrap: wrap;
}

.decision-btn {
    min-width: 220px;
    height: 48px;
    background: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    font-size: 0.85rem;
    letter-spacing: 0.15em;
    cursor: pointer;
    padding: 0 2rem;
    transition: none;
}

.decision-btn:hover {
    border-width: 2px;
    background: rgba(0, 255, 0, 0.05);
}

.decision-btn:active {
    background: #00FF00;
    color: #000000;
}

/* ============================================================
   TELEMETRY DATA GRID
   Large-character cognitive sovereignty parameters
   ============================================================ */

.telemetry-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1px;
    background: #00FF00;
    border: 2px solid #00FF00;
    margin: 1.5rem 0;
}

.telemetry-row {
    display: grid;
    grid-template-columns: 280px 1fr 140px;
    gap: 1px;
    background: #00FF00;
}

.telemetry-label {
    background: #000000;
    color: #00FF00;
    padding: 1rem 1.5rem;
    font-size: 0.8rem;
    letter-spacing: 0.1em;
    display: flex;
    align-items: center;
}

.telemetry-bar-container {
    background: #000000;
    padding: 0.75rem 1rem;
    display: flex;
    align-items: center;
}

.telemetry-bar-fill {
    height: 16px;
    background: #00FF00;
    transition: none;
}

.telemetry-value {
    background: #000000;
    color: #00FF00;
    padding: 1rem 1.5rem;
    font-size: 1.8rem;
    font-weight: bold;
    letter-spacing: 0.05em;
    display: flex;
    align-items: center;
    justify-content: center;
    animation: subtleFlicker 3s ease-in-out infinite;
}

/* 注意力阈值高亮 — 当阈值超过0.75时 */
.telemetry-value.warning-high {
    color: #FF2A2A !important;
    animation: redPulse 2s ease-in-out infinite !important;
}

/* 认知带宽低亮 — 当带宽低于0.4时 */
.telemetry-value.danger-low {
    color: #FF2A2A !important;
}

/* ============================================================
   OBSERVATION REPORT BLOCK
   Cold observer output display
   ============================================================ */

.observation-block {
    border: 2px solid #00FF00;
    padding: 2rem;
    margin: 2rem 0;
    background: #000000;
    color: #00FF00;
    font-size: 0.9rem;
    line-height: 1.7;
    letter-spacing: 0.05em;
    white-space: pre-wrap;
    overflow-x: auto;
}

.observation-block .brain-colony-red {
    color: #FF2A2A;
    font-weight: bold;
}

.observation-block .brain-colony-yellow {
    color: #FFAA00;
}

.observation-block .brain-colony-green {
    color: #4AF626;
}

/* ============================================================
   FATE CHART CONTAINER
   ============================================================ */

.fate-chart-container {
    border: 2px solid #00FF00;
    margin: 2rem 0;
    padding: 1rem;
    background: #000000;
    overflow-x: auto;
}

.fate-chart-container svg {
    display: block;
    max-width: 100%;
    height: auto;
}

/* ============================================================
   TRUTH REPORT CONTAINER
   Pure text, phosphor green on void black
   ============================================================ */

.truth-report-block {
    border: 2px solid #00FF00;
    padding: 2rem;
    margin: 2rem 0;
    background: #000000;
    color: #00FF00;
    font-size: 0.78rem;
    line-height: 1.4;
    letter-spacing: 0.04em;
    white-space: pre;
    overflow-x: auto;
    font-family: "JetBrains Mono", "Courier New", monospace !important;
}

/* ============================================================
   AGE SLIDER OVERRIDES
   ============================================================ */

.age-slider-container {
    margin: 1rem 0 2rem 0;
}

/* Streamlit slider override */
div[data-testid="stSlider"] > div {
    color: #00FF00 !important;
}

div[data-testid="stSlider"] [data-testid="stThumbValue"] {
    background: #00FF00 !important;
    color: #000000 !important;
    font-family: "JetBrains Mono", monospace !important;
}

/* ============================================================
   SYSTEM STATUS BAR — bottom terminal chrome
   ============================================================ */

.system-status-bar {
    border-top: 2px solid #00FF00;
    margin-top: 3rem;
    padding: 0.75rem 0;
    display: flex;
    justify-content: space-between;
    color: #00FF00;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
}

.system-status-bar .status-left,
.system-status-bar .status-right {
    display: flex;
    gap: 2rem;
}

.status-indicator {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: #00FF00;
    margin-right: 0.5rem;
    animation: cursorBlink 2s step-end infinite;
}

.status-indicator.active {
    background: #4AF626;
    animation: none;
}

.status-indicator.warning {
    background: #FF2A2A;
    animation: cursorBlink 0.5s step-end infinite;
}

.status-indicator.deepseek {
    background: #FFAA00;
    animation: subtleFlicker 2s ease-in-out infinite;
}

/* ============================================================
   SECTION DIVIDER — full-width phosphor rule
   ============================================================ */

.section-divider {
    border: none;
    border-top: 2px solid #00FF00;
    margin: 2rem 0;
    width: 100%;
}

.section-divider.dashed {
    border-top: 1px dashed #00FF00;
}

/* ============================================================
   TITLE BAR — top terminal chrome
   ============================================================ */

.terminal-title-bar {
    border-bottom: 2px solid #00FF00;
    padding: 1rem 0;
    margin-bottom: 2rem;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
}

.terminal-title {
    color: #00FF00;
    font-size: clamp(1.2rem, 3vw, 1.6rem);
    letter-spacing: 0.12em;
    font-weight: bold;
}

.terminal-meta {
    color: #00FF00;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    display: flex;
    gap: 2rem;
}

/* ============================================================
   BRAIN COLONY ALERT BANNER
   ============================================================ */

@keyframes alertBorderFlash {
    0%, 100% { border-color: #FF2A2A; }
    50%      { border-color: rgba(255, 42, 42, 0.3); }
}

.brain-colony-alert {
    border: 2px solid #FF2A2A;
    padding: 1.5rem;
    margin: 1.5rem 0;
    background: rgba(255, 42, 42, 0.05);
    color: #FF2A2A;
    font-size: 0.85rem;
    letter-spacing: 0.06em;
    line-height: 1.6;
    animation: alertBorderFlash 2s ease-in-out infinite;
}

.brain-colony-alert .alert-prefix {
    font-weight: bold;
    font-size: 1rem;
}

/* ============================================================
   STREAMLIT ELEMENT OVERRIDES
   ============================================================ */

div.stButton > button {
    min-width: 220px !important;
    height: 48px !important;
    background: #000000 !important;
    color: #00FF00 !important;
    border: 1px solid #00FF00 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.15em !important;
    font-family: "JetBrains Mono", monospace !important;
    cursor: pointer !important;
    position: relative !important;
}

div.stButton > button:hover {
    border-width: 2px !important;
    background: rgba(0, 255, 0, 0.05) !important;
}

div.stButton > button:active {
    background: #00FF00 !important;
    color: #000000 !important;
}

div.stButton > button:active::after {
    content: "";
    position: absolute;
    inset: 0;
    animation: phosphorBurn 0.25s ease-out;
    pointer-events: none;
}

/* 随波逐流按钮覆盖 */
div.stButton.drift-st-btn > button {
    border: 1px solid rgba(255, 42, 42, 0.4) !important;
    color: rgba(255, 42, 42, 0.9) !important;
}

div.stButton.drift-st-btn > button:hover {
    border-color: #FF2A2A !important;
    color: #FF2A2A !important;
    animation: redPulse 2s ease-in-out infinite,
               redPulseBg 2s ease-in-out infinite;
}

div.stButton.drift-st-btn > button:active {
    background: #FF2A2A !important;
    color: #000000 !important;
}

/* 深度阅读按钮覆盖 */
div.stButton.deepread-st-btn > button:hover {
    border-color: #4AF626 !important;
    color: #4AF626 !important;
    animation: enlightenGlow 1.5s ease-in-out infinite;
}

div.stButton.deepread-st-btn > button:active {
    animation: brightnessBoost 0.3s ease-out;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
    background: #000000;
}

::-webkit-scrollbar-thumb {
    background: #00FF00;
    border: none;
}

::-webkit-scrollbar-track {
    background: #000000;
}

/* Selection */
::selection {
    background: #00FF00;
    color: #000000;
}

/* Focus outline */
*:focus {
    outline: 1px solid #00FF00 !important;
    outline-offset: 2px !important;
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# TERMINAL INTERFACE — MAIN CONTENT
# ═══════════════════════════════════════════════════════════════

st.markdown('<div class="causal-container">', unsafe_allow_html=True)

# --- Terminal Title Bar ---
st.markdown("""
<div class="terminal-title-bar">
    <span class="terminal-title">
        [+] LIFE OBSERVATORY TERMINAL
    </span>
    <span class="terminal-meta">
        <span>UNIT / D-01</span>
        <span>REV 3.0</span>
        <span>DEEPSEEK-R4</span>
        <span>SECURE_CHANNEL</span>
    </span>
</div>
""", unsafe_allow_html=True)

# --- Truth-Output-Block: Typewriter Intro ---
st.markdown("""
<div class="container-header">
    >>> PRIMARY_TELEMETRY_STREAM — COLD_OBSERVER_ACTIVE
</div>
""", unsafe_allow_html=True)

truth_placeholder = st.empty()

STATUS_TEXT = "STATUS: CAUSAL_OBSERVATION_SYSTEM_INITIALIZED__DEEPSEEK_R4_ONLINE"

displayed = ""
for char in STATUS_TEXT:
    displayed += char
    truth_placeholder.markdown(
        f'<div class="truth-output-block">'
        f'<span class="prefix">>>> </span>{displayed}'
        f'<span class="cursor-blink">█</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
    time.sleep(0.06)

truth_placeholder.markdown(
    f'<div class="truth-output-block">'
    f'<span class="prefix">>>> </span>{displayed}'
    f'</div>',
    unsafe_allow_html=True,
)

# --- Section Divider ---
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# --- Age Slider ---
st.markdown("""
<div class="container-header">
    /// SUBJECT_PARAMETERS: AGE_CONFIGURATION
</div>
""", unsafe_allow_html=True)

user_age = st.slider(
    "[观测对象年龄] OBSERVATION_SUBJECT_AGE",
    min_value=10,
    max_value=80,
    value=st.session_state.user_age,
    step=1,
    format="%d Y",
    key="age_slider",
)
st.session_state.user_age = user_age

# --- Section Divider ---
st.markdown('<hr class="section-divider dashed">', unsafe_allow_html=True)

# --- Cognitive Sovereignty Telemetry Grid ---
st.markdown("""
<div class="container-header">
    /// TELEMETRY_STREAM: COGNITIVE_SOVEREIGNTY_PARAMETERS
</div>
""", unsafe_allow_html=True)

t = st.session_state.telemetry

telemetry_params = [
    ("AGENCY_INDEX",      t.agency_index),
    ("PERCEPTION_DEPTH",  t.perception_depth),
    ("DECISION_LATENCY",  t.decision_latency),
    ("TRUTH_ALIGNMENT",   t.truth_alignment),
    ("ENTROPY_TOLERANCE", t.entropy_tolerance),
    ("CAUSAL_BANDWIDTH",  t.causal_bandwidth),
]

st.markdown('<div class="telemetry-grid">', unsafe_allow_html=True)

for label, value in telemetry_params:
    bar_width = int(value * 100)

    # 确定特殊样式
    extra_class = ""
    if label == "ENTROPY_TOLERANCE" and value > 0.75:
        extra_class = " warning-high"
    elif label == "CAUSAL_BANDWIDTH" and value < 0.4:
        extra_class = " danger-low"

    st.markdown(f"""
    <div class="telemetry-row">
        <div class="telemetry-label">[{label}]</div>
        <div class="telemetry-bar-container">
            <div class="telemetry-bar-fill" style="width: {bar_width}%;"></div>
        </div>
        <div class="telemetry-value{extra_class}">{value:.4f}</div>
    </div>
    """, unsafe_allow_html=True)

# 衍生指标显示
at = t.attention_threshold
bw = t.cognitive_bandwidth
pc = t.path_collapse_risk

at_class = " warning-high" if at > 0.75 else ""
bw_class = " danger-low" if bw < 0.4 else ""
pc_class = " warning-high" if pc > 0.6 else ""

st.markdown(f"""
<div class="telemetry-row">
    <div class="telemetry-label" style="color: #FFAA00;">[ATTENTION_THR]</div>
    <div class="telemetry-bar-container">
        <div class="telemetry-bar-fill" style="width: {int(at * 100)}%; background: #FFAA00;"></div>
    </div>
    <div class="telemetry-value{at_class}">{at:.4f}</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="telemetry-row">
    <div class="telemetry-label" style="color: #4AF626;">[COG_BANDWIDTH]</div>
    <div class="telemetry-bar-container">
        <div class="telemetry-bar-fill" style="width: {int(bw * 100)}%; background: #4AF626;"></div>
    </div>
    <div class="telemetry-value{bw_class}">{bw:.4f}</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="telemetry-row">
    <div class="telemetry-label" style="color: #FF2A2A;">[PATH_COLLAPSE]</div>
    <div class="telemetry-bar-container">
        <div class="telemetry-bar-fill" style="width: {int(pc * 100)}%; background: #FF2A2A;"></div>
    </div>
    <div class="telemetry-value{pc_class}">{pc:.1%}</div>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# --- 大脑殖民风险警报 ---
if at > 0.75:
    st.markdown(f"""
    <div class="brain-colony-alert">
        <span class="alert-prefix">[!!!] BRAIN_COLONY_ALERT: </span>
        注意力阈值 {at:.4f} 已超出安全极限。观测对象的神经系统正在被算法优化为被动消费单元。
        在广告竞价系统中，此对象被标记为『高价值低抵抗力目标』。
        每次刷新推荐流，都在为大数据模型贡献训练样本。对象正在从『思考者』向『数据点』退化。
    </div>
    """, unsafe_allow_html=True)

# --- Section Divider ---
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


# --- Decision-Button-Group ---
st.markdown("""
<div class="container-header">
    /// AVAILABLE_DIRECTIVES — 选择你的下一帧
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown(
        '<div class="deepread-st-btn" style="display:inline-block;">'
        '<style>div.deepread-st-btn div.stButton > button { '
        '  border-color: #00FF00 !important; background: rgba(0,255,0,0.02) !important; '
        '} '
        'div.deepread-st-btn div.stButton > button:hover { '
        '  animation: enlightenGlow 1.5s ease-in-out infinite !important; '
        '  border-color: #4AF626 !important; '
        '} '
        'div.deepread-st-btn div.stButton > button:active { '
        '  animation: brightnessBoost 0.3s ease-out !important; '
        '}</style>',
        unsafe_allow_html=True,
    )
    st.button(
        "[ DEEP_READ ] 深度阅读",
        key="btn_deep_read",
        on_click=on_deep_read,
        use_container_width=True,
    )

with col2:
    st.markdown(
        '<div class="drift-st-btn" style="display:inline-block;"></div>',
        unsafe_allow_html=True,
    )
    st.button(
        "[ DRIFT ] 随波逐流",
        key="btn_drift",
        on_click=on_drift,
        use_container_width=True,
    )

# --- Action Feedback ---
if st.session_state.last_action == "deep_read":
    st.markdown("""
    <div class="truth-output-block" style="border-left-color: #4AF626; animation: enlightenGlow 2s ease-in-out;">
        <span class="prefix">>>> </span>确认：深度阅读指令已执行。
        认知带宽 +0.05 | 注意力阈值 -0.06
        观测系统记录：对象选择抵抗算法殖民。
    </div>
    """, unsafe_allow_html=True)
elif st.session_state.last_action == "drift":
    st.markdown("""
    <div class="truth-output-block" style="border-left-color: #FF2A2A; animation: redPulse 2s ease-in-out;">
        <span class="prefix">>>> </span>确认：随波逐流指令已执行。
        认知带宽 -0.06 | 注意力阈值 +0.07
        观测系统记录：对象正在主动加速自身的数据化进程。
    </div>
    """, unsafe_allow_html=True)

# --- OBSERVE Button ---
st.markdown('<hr class="section-divider dashed">', unsafe_allow_html=True)

st.markdown("""
<div class="container-header">
    /// EXECUTE: COLD_OBSERVATION
</div>
""", unsafe_allow_html=True)

st.button(
    "[ OBSERVE ] 执行冷峻观测",
    key="btn_observe",
    on_click=on_observe,
    use_container_width=True,
)

# --- Observation Result ---
if st.session_state.observation_result:
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    st.markdown("""
    <div class="container-header">
        >>> DEEPSEEK-R4_COLD_OBSERVER_OUTPUT
    </div>
    """, unsafe_allow_html=True)

    obs_text = st.session_state.observation_result
    obs_text_escaped = obs_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    # 注入颜色类
    if "RED" in obs_text:
        obs_text_escaped = obs_text_escaped.replace("RED", '<span class="brain-colony-red">RED</span>')
    if "YELLOW" in obs_text:
        obs_text_escaped = obs_text_escaped.replace("YELLOW", '<span class="brain-colony-yellow">YELLOW</span>')
    if "GREEN" in obs_text:
        obs_text_escaped = obs_text_escaped.replace("GREEN", '<span class="brain-colony-green">GREEN</span>')

    st.markdown(f"""
    <div class="observation-block">
{obs_text_escaped}
    </div>
    """, unsafe_allow_html=True)

# --- Fate Chart ---
if st.session_state.show_fate_chart and st.session_state.observation_result:
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    st.markdown("""
    <div class="container-header">
        /// FATE_FRACTURE_CHART: COGNITIVE_TRAJECTORY_WITH_25Y_COLLAPSE
    </div>
    """, unsafe_allow_html=True)

    fate_svg = generate_fate_chart_svg(
        telemetry=st.session_state.telemetry,
        user_age=st.session_state.user_age,
        width=800,
        height=400,
    )

    st.markdown(f"""
    <div class="fate-chart-container">
        {fate_svg}
    </div>
    """, unsafe_allow_html=True)

    # 图表结语
    pc_val = st.session_state.telemetry.path_collapse_risk
    if pc_val > 0.6:
        collapse_verdict = "有些门，已经由于你此刻的松懈，从概率云中永久删除了。这不是比喻。"
    elif pc_val > 0.3:
        collapse_verdict = "部分路径正在退相干。概率云中的未来分支正在减少。这是可测量的物理过程。"
    else:
        collapse_verdict = "当前路径保持开放。但每放弃一次深度思考，就有一条分支被删除。没有例外。"

    st.markdown(f"""
    <div class="truth-output-block" style="border-left-color: #FF2A2A;">
        <span class="prefix" style="color: #FF2A2A;">[结语] >>> </span>{collapse_verdict}
    </div>
    """, unsafe_allow_html=True)

    # --- Generate Truth Report Button ---
    st.markdown('<hr class="section-divider dashed">', unsafe_allow_html=True)

    st.markdown("""
    <div class="container-header">
        /// TRUTH_REPORT: GENERATE_PERMANENT_RECORD
    </div>
    """, unsafe_allow_html=True)

    st.button(
        "[ REPORT ] 生成真相报告",
        key="btn_report",
        on_click=on_generate_report,
        use_container_width=True,
    )

# --- Truth Report ---
if st.session_state.show_truth_report and st.session_state.observation_result:
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    report_text = generate_truth_report(
        telemetry=st.session_state.telemetry,
        observation=st.session_state.observation_result,
        user_age=st.session_state.user_age,
    )

    report_escaped = report_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    st.markdown(f"""
    <div class="truth-report-block">
{report_escaped}
    </div>
    """, unsafe_allow_html=True)


# --- System Status Bar ---
observer = st.session_state.observer
obs_count = observer.observation_count
ds_status = "ACTIVE" if os.environ.get("DEEPSEEK_API_KEY", "") else "LOCAL_FALLBACK"

st.markdown(f"""
<div class="system-status-bar">
    <div class="status-left">
        <span><span class="status-indicator active"></span>SYS: NOMINAL</span>
        <span><span class="status-indicator deepseek"></span>DEEPSEEK: {ds_status}</span>
        <span><span class="status-indicator"></span>UPLINK: ACTIVE</span>
    </div>
    <div class="status-right">
        <span>OBS_COUNT: {obs_count:03d}</span>
        <span>LAT: 0.003ms</span>
        <span>TIME: {time.strftime("%H:%M:%S")} UTC</span>
        <span>(c) OBS.CORP</span>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Close Causal-Container ---
st.markdown('</div>', unsafe_allow_html=True)
