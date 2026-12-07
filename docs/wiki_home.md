<p align="center">
  <img src="https://raw.githubusercontent.com/Shivam-Jha96/gsp/master/assets/valence_social_preview.png" alt="Valence — Quantitative Macroeconomic Sentiment & Directional Signal Engine" width="100%" />
</p>

<h1 align="center">Valence Technical Wiki</h1>

<p align="center">
  <strong>Open-Source Quantitative Macroeconomic Sentiment &amp; Directional Signal Engine</strong>
</p>

<p align="center">
  <a href="https://valence.streamlit.app/"><img src="https://img.shields.io/badge/Live_Terminal-Valence_App-10b981?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Terminal" /></a>
  <a href="https://github.com/Shivam-Jha96/gsp/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/Shivam-Jha96/gsp/ci.yml?style=for-the-badge&label=CI&logo=github" alt="CI Status" /></a>
  <a href="https://github.com/Shivam-Jha96/gsp/actions/workflows/deploy.yml"><img src="https://img.shields.io/github/actions/workflow/status/Shivam-Jha96/gsp/deploy.yml?style=for-the-badge&label=Pipeline&logo=githubactions" alt="Pipeline Status" /></a>
  <a href="https://github.com/Shivam-Jha96/gsp/actions/workflows/health_check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Shivam-Jha96/gsp/health_check.yml?style=for-the-badge&label=Health&logo=statuspage" alt="Health Check" /></a>
  <a href="https://github.com/Shivam-Jha96/gsp/actions/workflows/update_okf.yml"><img src="https://img.shields.io/github/actions/workflow/status/Shivam-Jha96/gsp/update_okf.yml?style=for-the-badge&label=OKF_Cron&logo=googlegemini" alt="OKF Updater" /></a>
</p>

<p align="center">
  <a href="#-at-a-glance">At a Glance</a> &bull;
  <a href="#1-executive-summary--core-philosophy">Core Philosophy</a> &bull;
  <a href="#2-the-system-one-paradigm-tri-level-architecture-comparison">System-One CLM</a> &bull;
  <a href="#3-8-tier-operational-dataflow--architecture">Architecture</a> &bull;
  <a href="#4-quantitative-research--scoring-mathematics">Scoring Math</a> &bull;
  <a href="#5-open-intelligence-terminal-guide">Terminal Guide</a> &bull;
  <a href="#6-dynamic-objective-knowledge-framework-okf">OKF Engine</a> &bull;
  <a href="#7-empirical-benchmarking--llm-comparison">Benchmarks</a> &bull;
  <a href="#8-production-operations--resiliency-matrix">Operations</a> &bull;
  <a href="#9-regulatory-disclaimers--data-terms">Disclaimers</a>
</p>

---

**[Valence](https://valence.streamlit.app/)** *(formerly Global Sentiment Platform / GSP)* is an open-source quantitative macroeconomic sentiment and directional signal engine. It continuously ingests geopolitical and financial news across four major economic hubs (**United States, India, United Kingdom, and Japan**), computes deterministic market sentiment via **Contrastive Language Models (`CLM-8B System-One`)**, persists vertically partitioned time-series signals in PostgreSQL, derives volatility-adaptive Exponential Moving Average (**EMA**) directional stances, and streams low-latency telemetry to an institutional dark-mode Streamlit terminal.

<details>
<summary><strong>Table of Contents — Full Section Index</strong></summary>

1. [At a Glance](#-at-a-glance)
   - [The Real-World Problem We Are Solving](#the-real-world-problem-we-are-solving)
   - [What Valence Delivers](#what-valence-delivers)
   - [How Valence Helps You](#how-valence-helps-you)
2. [Executive Summary & Core Philosophy](#1-executive-summary--core-philosophy)
3. [The System-One Paradigm: Tri-Level Architecture Comparison](#2-the-system-one-paradigm-tri-level-architecture-comparison)
4. [8-Tier Operational Dataflow & Architecture](#3-8-tier-operational-dataflow--architecture)
5. [Quantitative Research & Scoring Mathematics](#4-quantitative-research--scoring-mathematics)
6. [Open Intelligence Terminal Guide](#5-open-intelligence-terminal-guide)
7. [Dynamic Objective Knowledge Framework (OKF)](#6-dynamic-objective-knowledge-framework-okf)
8. [Empirical Benchmarking & LLM Comparison](#7-empirical-benchmarking--llm-comparison)
9. [Production Operations & Resiliency Matrix](#8-production-operations--resiliency-matrix)
10. [Regulatory Disclaimers & Data Terms](#9-regulatory-disclaimers--data-terms)

</details>

---

## 🌟 At a Glance

> [!NOTE]
> **Executive Overview:** Valence acts as an open-source **"weather radar"** for global financial markets. It replaces sensationalist news chatter and hallucinating chatbots with deterministic, mathematically calibrated sentiment scores computed directly from breaking macroeconomic events.

### The Real-World Problem We Are Solving

Every trading session brings a deluge of central bank decisions, inflation prints, geopolitical shocks, earnings releases, and trade policy bulletins—creating three structural problems for market participants:

<table>
  <tr>
    <td width="33%" valign="top">
      <h4>📰 Information Overload</h4>
      <p>Sifting through dozens of articles every morning across US, Indian, UK, and Japanese markets takes hours and fragments focus.</p>
    </td>
    <td width="33%" valign="top">
      <h4>🎭 Sensationalism &amp; Emotion</h4>
      <p>Financial headlines optimize for clicks—amplifying crash fear or rally hype—pushing investors into reactive FOMO or panic selling.</p>
    </td>
    <td width="33%" valign="top">
      <h4>🤖 The Chatbot Dilemma</h4>
      <p>Autoregressive chatbots generate verbose summaries that can hallucinate facts, drift across prompts, and output inconsistent stances.</p>
    </td>
  </tr>
</table>

### What Valence Delivers

**Valence converts raw global financial news into a structured, continuous macroeconomic pulse—running autonomously 24/7:**

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>📡 24/7 Multi-Hub News Ingestion</h4>
      <p>Continuously monitors <strong>44+ geotargeted &amp; central bank RSS channels</strong> across the <strong>United States, India, United Kingdom, and Japan</strong> (Fed, RBI, BoE, BoJ, and regional publishers).</p>
    </td>
    <td width="50%" valign="top">
      <h4>🧹 Deterministic Noise &amp; Duplicate Filtering</h4>
      <p>Compiled regex word-boundary trees reject cross-region contaminants, while SHA-256 canonical fingerprinting eliminates duplicate stories across a 48-hour lookback window.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🌡️ Zero-Hallucination Market Thermometer</h4>
      <p>Scores each headline against regional macroeconomic rules using contrastive projection onto three orthogonal market hypotheses:</p>
      <ul>
        <li><code>Bullish (+)</code> — Expansion, growth, or dovish liquidity support</li>
        <li><code>Bearish (-)</code> — Contraction, inflation shock, or tightening risk</li>
        <li><code>Neutral (0)</code> — Routine baseline noise (attenuated &amp; gated)</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>📈 Underlying Tide via Adaptive EMA</h4>
      <p>Individual headlines fluctuate noisily hour to hour. Valence links scores into recursive <strong>4P &amp; 12P Exponential Moving Averages</strong> filtered by a volatility-adaptive deadband (<code>&theta;<sub>band</sub></code>) to reveal true regime shifts.</p>
    </td>
  </tr>
</table>

### How Valence Helps You

| Benefit | What It Means in Practice |
| :--- | :--- |
| **⏱️ Instant Macro Pulse** | Glance at the live terminal in 10 seconds to read directional sentiment across US, India, UK, and Japan. |
| **🎯 Emotion-Free Grounding** | Replace clickbait narratives with reproducible mathematical probabilities and entropy-gated signals. |
| **🌐 Cross-Market Context** | Track how US Fed shifts or commodity shocks ripple across Nifty 50, FTSE 100, and Nikkei 225 sentiment. |
| **🔍 100% Open & Verifiable** | Inspect every scored headline, active OKF rule context, and the append-only [`forward_test_ledger.csv`](https://github.com/Shivam-Jha96/gsp/blob/master/reports/forward_test_ledger.csv). |

---

## 1. Executive Summary & Core Philosophy

Conventional financial NLP pipelines rely on autoregressive generative LLMs (GPT-4, Claude, Llama), introducing token-sampling entropy, high per-call latency (`1,200–2,500 ms`), JSON formatting failures, and subjective confidence clustering (e.g., arbitrary `0.8` vs `0.2` outputs).

**Valence eliminates generative token decoding entirely**, standing on four architectural pillars:

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>1. System-One Metric Projection</h4>
      <p>Projects financial text directly into a continuous metric hypersphere, evaluating orthogonal candidate hypotheses with exact probabilities summing to <code>P(Bullish) + P(Bearish) + P(Neutral) = 1.0</code>.</p>
    </td>
    <td width="50%" valign="top">
      <h4>2. Strict Vertical DB Partitioning</h4>
      <p>Decouples lightweight analytical time-series scans (<code>event_signals</code> with BRIN &amp; B-Tree indexes) from heavy document payloads (<code>event_payloads</code>) in Supabase PostgreSQL.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>3. GitOps Macroeconomic Reasoning</h4>
      <p>Macro policy heuristics live in declarative regional Objective Knowledge Framework (<code>*.okf.md</code>) files, updated daily by Gemini cron jobs without code redeployments.</p>
    </td>
    <td width="50%" valign="top">
      <h4>4. Decoupled Serverless Topologies</h4>
      <p>Ingestion (GitHub Actions), AI Inference (Modal A10G running <code>vLLM Qwen3-8B</code> + <code>contrastive-lm</code>), Storage (Supabase), and UI (Streamlit Cloud) scale independently.</p>
    </td>
  </tr>
</table>

---

## 2. The System-One Paradigm: Tri-Level Architecture Comparison

Valence runs a **100% self-hosted, sovereign contrastive inference pipeline** (`CLM-8B System-One`) on a private Modal serverless NVIDIA A10G container (`vLLM` serving `Qwen/Qwen3-8B` + `contrastive-lm` ASGI endpoint in [`src/ai_engine/modal_app.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ai_engine/modal_app.py)). **Valence does not rely on proprietary third-party SaaS wrappers**—requests dispatch through a lightweight native HTTP client ([`src/ai_engine/clm_client.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ai_engine/clm_client.py)).

| Evaluation Dimension | Generative LLMs *(Autoregressive)* | Vanilla Contrastive Baseline | Valence CLM System-One Engine |
| :--- | :--- | :--- | :--- |
| **Scoring Mechanism** | Generates text tokens / prompted JSON | Contrastive representation / choice probs | **Bipolar Simplex Projection + Spread ($S_{\text{rel}}$)** |
| **Inference Latency** | `1,200–2,500 ms` / headline | `70–500 ms` / call (hosted API) | **`180–350 ms` warm API / batch** *(serverless A10G)* |
| **Output Stability** | Prone to schema drift &amp; hallucinations | Deterministic choice probabilities ($P_i \in [0, 1]$) | **Deterministic continuous momentum (`-100` to `+100`)** |
| **Confidence Calibration** | Qualitative clustering (`0.8` vs `0.2`) | Raw probabilities; uncalibrated spread | **Calibrated relative conviction ($S_{\text{rel}}$) + Entropy Gate ($H_2$)** |
| **Signal Noise Handling** | Routine news easily misclassified | Prone to neutral flatlining ($P \ge 0.90$) | **Non-linear neutral attenuation factor ($M$)** |
| **Macro Conditioning** | Unstructured prompts; attention drift | Static criteria; no regime awareness | **Dynamic regional OKF priors + asset-class criteria** |
| **Execution Integration** | Regex parsing &amp; ad-hoc heuristics | Discrete outputs; no temporal smoothing | **Vectorized 4P/12P EMA + adaptive $\theta_{\text{band}}$ deadband** |

> [!IMPORTANT]
> **Calibration & Benchmark Splits:** The 500-sample NLP calibration benchmark reported in [Section 7](#7-empirical-benchmarking--llm-comparison) was evaluated against hand-curated bulletins in [`knowledge/benchmark/macro_golden_dataset.json`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/benchmark/macro_golden_dataset.json) sourced from public financial benchmark collections and official central bank communiqu&eacute;s. All evaluation events are strictly out-of-sample.

---

## 3. 8-Tier Operational Dataflow & Architecture

Valence operates across eight decoupled tiers—spanning automated 2-hour ingestion cycles, serverless GPU contrastive scoring, vertically partitioned storage, forward ledger telemetry, daily OKF updates, and 6-hour health probes.

```mermaid
flowchart TD
    subgraph T1["Tier 1 — Ingestion & Gatekeeping (GitHub Actions)"]
        RSS["44+ Geotargeted & Central Bank RSS Feeds<br/>Fed · RBI · BoE · BoJ · US / IN / UK / JP"]
        CLS["RegionalAffinityClassifier<br/>Weighted Regex Word-Boundary Trees"]
        DEDUP["NewsDeduplicator<br/>SHA-256 Fingerprints (48h Window)"]
        RSS --> CLS --> DEDUP
    end

    subgraph T2["Tier 2 & 3 — Sovereign AI & Quantitative Math"]
        OKF[("Regional OKF Rules<br/>knowledge/regions/*/macro.okf.md")]
        GPU["Modal Serverless A10G GPU<br/>vLLM Qwen3-8B + CLM-v0.1-8B ASGI"]
        SIMPLEX["2-Simplex Projection<br/>P(Bullish), P(Bearish), P(Neutral)"]
        MATH["Entropy Gate (H₂ ≤ 0.96) · S_rel · M<br/>Directional Score ∈ [-100, +100]"]
        DEDUP --> GPU
        OKF -.->|Macro Priors| GPU
        GPU --> SIMPLEX --> MATH
    end

    subgraph T4["Tier 4 — Vertically Partitioned PostgreSQL (Supabase)"]
        SIG[("event_signals<br/>Scores, Regions, Tickers, Audit Hash")]
        PAY[("event_payloads<br/>Raw Headlines, Links, OKF Snapshot")]
        RUNS[("pipeline_runs<br/>Ingestion & Scoring Telemetry")]
        MATH --> SIG
        MATH --> PAY
        MATH --> RUNS
    end

    subgraph T5["Tier 5 — Signal Engine & Forward Ledger"]
        EMA["Multi-Window Recursive EMA (4P & 12P)<br/>Volatility Deadband θ_band ∈ [5.0, 15.0]"]
        LEDGER["Append-Only Forward Ledger<br/>reports/forward_test_ledger.csv"]
        SIG --> EMA --> LEDGER
    end

    subgraph T6["Tier 6 — Open Intelligence Terminal"]
        UI["Modular Streamlit Dashboard (src/ui/)<br/>@st.fragment Feed · Plotly Surface · Track Record"]
        SIG --> UI
        PAY --> UI
        RUNS --> UI
        LEDGER --> UI
    end

    subgraph T78["Tier 7 & 8 — Autonomous Governance & Health"]
        CRON["Daily OKF & Fortnightly Constituent Updaters<br/>Google Gemini Flash → git push master"]
        PROBE["6-Hour Operational Health Probe<br/>scripts/health_check.py → RSS / DB / Modal"]
        CRON -->|Updates| OKF
        PROBE -.->|Monitors| T1
        PROBE -.->|Monitors| GPU
        PROBE -.->|Monitors| SIG
    end

    classDef ingest fill:#0f172a,stroke:#38bdf8,stroke-width:1.5px,color:#f8fafc
    classDef ai fill:#1e1b4b,stroke:#818cf8,stroke-width:1.5px,color:#f8fafc
    classDef db fill:#022c22,stroke:#10b981,stroke-width:1.5px,color:#f8fafc
    classDef signal fill:#271502,stroke:#f59e0b,stroke-width:1.5px,color:#f8fafc
    classDef ui fill:#064e3b,stroke:#34d399,stroke-width:1.5px,color:#f8fafc
    classDef ops fill:#2e1065,stroke:#c084fc,stroke-width:1.5px,color:#f8fafc

    class RSS,CLS,DEDUP ingest
    class OKF,GPU,SIMPLEX,MATH ai
    class SIG,PAY,RUNS db
    class EMA,LEDGER signal
    class UI ui
    class CRON,PROBE ops
```

### Architectural Tier Breakdown

| Tier | Module / Entrypoint | Core Responsibility |
| :--- | :--- | :--- |
| **1. Geotargeted & Central Bank Ingestion** | [`src/ingestion/poller.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ingestion/poller.py) | Queries 44+ RSS channels with exact quoting (`"%22{ticker}%22"`), regional editions (`gl=US/IN/GB/JP`), and direct central bank feeds (Fed, RBI, BoE, BoJ). |
| **2. Regex Affinity & Deduplication** | [`classifier.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ingestion/classifier.py) · [`dedup.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ingestion/dedup.py) | Pre-compiles word-boundary regex trees across index tickers (`3.0x`), constituents (`2.0x`), and macro anchors (`1.0x`), backed by intra-run + 48h DB SHA-256 deduplication. |
| **3. Modal Serverless CLM Inference** | [`src/ai_engine/modal_app.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ai_engine/modal_app.py) | Serves `Qwen/Qwen3-8B` + `CLM-v0.1-8B` projection heads on an NVIDIA A10G ASGI mount, bypassing proxy deadlocks and computing 2-simplex posteriors. |
| **4. Quantitative Scoring & Entropy Gate** | [`src/main.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/main.py) | Evaluates Shannon entropy ($H_2 \le 0.96$), relative spread ($S_{\text{rel}}$), and neutral attenuation ($M$) to emit calibrated scores in `[-100, +100]`. |
| **5. Vertical DB Partitioning** | [`src/database/schemas.sql`](https://github.com/Shivam-Jha96/gsp/blob/master/src/database/schemas.sql) | Isolates numerical vectors (`id`, `timestamp`, `sentiment_score`, `market_region`, `index_ticker`, audit metadata) in `event_signals` from heavy JSON/text in `event_payloads`, plus `pipeline_runs` telemetry. |
| **6. Adaptive Signal Engine & Ledger** | [`src/signal_engine/`](https://github.com/Shivam-Jha96/gsp/tree/master/src/signal_engine) | Computes recursive 4P/12P EMAs, volatility-adaptive deadbands ($\theta_{\text{band}}(t) \in [5.0, 15.0]$), and logs out-of-sample forward signals (`ENABLE_TRADE_EXECUTION=false` in research MVP mode). |
| **7. Modular Intelligence Terminal** | [`src/ui/app.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ui/app.py) | Single-responsibility component suite (`src/ui/components/` + `styles.py`) with `@st.fragment`-isolated feed filtering and live forward track-record telemetry. |
| **8. Knowledge Governance & Health** | [`okf_updater.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/knowledge_engine/okf_updater.py) · [`health_check.py`](https://github.com/Shivam-Jha96/gsp/blob/master/scripts/health_check.py) | Daily Gemini OKF rule evolution and fortnightly constituent syncs guarded by diff-shrinkage checks, plus 6-hour RSS/Supabase/Modal health probes. |

---

## 4. Quantitative Research & Scoring Mathematics

Every headline passes through a deterministic seven-stage mathematical pipeline—from 2-simplex probability projection to hysteresis-filtered regime classification.

### Pipeline Mathematical Summary

| Stage | Mathematical Expression | Domain / Threshold | Purpose |
| :--- | :--- | :--- | :--- |
| **1. Simplex Projection** | $\mathbf{p} = [P(\text{Bull}),\ P(\text{Bear}),\ P(\text{Neut})]^\top$ | $\mathbf{p} \in \Delta^2,\ \sum p_c = 1.0$ | Grounded tri-partite posterior over orthogonal hypotheses |
| **2. Entropy Gate** | $H_2(\mathbf{p}) = -\sum_{c} P(c)\log_2 P(c)$ | Gate if $H_2(\mathbf{p}) > 0.96$ | Clamps ambiguous/contradictory events to `0.0` |
| **3. Relative Spread** | $S_{\text{rel}} = \frac{P(\text{Bull}) - P(\text{Bear})}{P(\text{Bull}) + P(\text{Bear}) + \epsilon}$ | $S_{\text{rel}} \in [-1.0,\ +1.0]$ | Isolates directional asymmetry from neutral mass |
| **4. Neutral Attenuation** | $M = \|S_{\text{rel}}\| \times (1.0 - 0.5 \times P(\text{Neut}))$ | $M \in [0.0,\ 1.0]$ | Dampens uninformative baseline announcements |
| **5. Directional Score** | $S_{\text{dir}} = \operatorname{sgn}(S_{\text{rel}}) \times M \times 100.0$ | $S_{\text{dir}} \in [-100.0,\ +100.0]$ | Final signed sentiment index stored in `event_signals` |
| **6. Recursive EMA** | $\text{EMA}_t = \alpha \cdot \bar{I}_t + (1 - \alpha)\cdot \text{EMA}_{t-1}$ | $\alpha = \frac{2}{W+1} = 0.40\ (W=4)$ | Temporal smoothing ($t_{1/2} \approx 1.36$ periods) |
| **7. Adaptive Deadband** | $\theta_{\text{band}}(t) = \operatorname{clamp}(5.0,\ 15.0,\ 5.0 + 0.25 \cdot \sigma_{20})$ | $\theta_{\text{band}} \in [5.0,\ 15.0]$ | Dual-EMA (4P/12P) hysteresis to eliminate whipsaws |

### Stage-by-Stage Equations

1. **Tri-Partite Simplex Projection** — The contextualized event $\mathbf{X} = \Phi(\mathcal{R}_{\text{region}}, \mathcal{P}_t)$ is projected onto unit hypersphere $\mathbb{S}^{k-1}$ and evaluated against canonical market anchors:
   $$\mathbf{p} = \begin{bmatrix} P(\text{Bullish}) \\ P(\text{Bearish}) \\ P(\text{Neutral}) \end{bmatrix} \in \Delta^2, \qquad P(\text{Bullish}) + P(\text{Bearish}) + P(\text{Neutral}) = 1.0$$

2. **Epistemic Shannon Entropy Gating ($H_2$)** — Filters high-uncertainty bulletins before directional scoring:
   $$H_2(\mathbf{p}) = -\sum_{c \in \{\text{Bull}, \text{Bear}, \text{Neut}\}} P(c) \log_2 P(c)$$
   *Gating Rule:* If $H_2(\mathbf{p}) > 0.96$, the bulletin is clamped to `Neutral` ($S_{\text{dir}} = 0.0$), preventing noisy events from triggering false conviction.

3. **Relative Directional Conviction ($S_{\text{rel}}$)** — Isolates directional conviction across active poles ($\epsilon = 10^{-9}$, guarded for directional mass $\le 10^{-5}$):
   $$S_{\text{rel}} = \frac{P(\text{Bullish}) - P(\text{Bearish})}{P(\text{Bullish}) + P(\text{Bearish}) + \epsilon} \in [-1.0,\ +1.0]$$

4. **Conviction & Neutral Attenuation Magnitude ($M$)** — Penalizes bulletins carrying high neutral probability mass:
   $$M = |S_{\text{rel}}| \times \bigl(1.0 - 0.5 \times P(\text{Neutral})\bigr)$$

5. **Signed Directional Score ($S_{\text{dir}}$)** — Maps calibrated conviction onto the terminal index range:
   $$S_{\text{dir}} = \operatorname{sgn}(S_{\text{rel}}) \times M \times 100.0 \in [-100.0,\ +100.0]$$

6. **Time-Series Exponential Moving Average ($\text{EMA}_\alpha$)** — Smooths raw headline volatility across hourly intervals:
   $$\text{EMA}_t = \alpha \cdot \bar{I}_t + (1 - \alpha) \cdot \text{EMA}_{t-1}, \qquad \alpha = \frac{2}{W + 1} = 0.40 \quad (W = 4\text{h})$$

7. **Volatility-Adaptive Regime Deadband ($\theta_{\text{band}}$)** — Scales hysteresis threshold dynamically using 20-period rolling standard deviation $\sigma_{20}$:
   $$\theta_{\text{band}}(t) = \operatorname{clamp}\bigl(5.0,\ 15.0,\ 5.0 + 0.25 \cdot \sigma_{\text{rolling}}(\text{EMA}, 20)\bigr)$$
   Stance transitions require $|\text{EMA}_t| \ge \theta_{\text{band}}(t)$ **and** directional consensus between the fast (`4P`) and slow (`12P`) EMAs.

> *For complete derivations, softmax proofs, and worked 4-decimal numerical examples, see [`docs/sentiment_math.md`](https://github.com/Shivam-Jha96/gsp/blob/master/docs/sentiment_math.md).*

---

## 5. Open Intelligence Terminal Guide

The Streamlit dashboard ([`src/ui/app.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ui/app.py)) enforces a permanent institutional dark palette (`#020617` canvas, `#0f172a` surfaces, `#10b981` bullish emerald, `#ef4444` bearish crimson) and is decomposed into single-responsibility modules under [`src/ui/components/`](https://github.com/Shivam-Jha96/gsp/tree/master/src/ui/components).

### Terminal Layout Architecture

<table>
  <tr>
    <td colspan="2" align="center"><strong>VALENCE &mdash; OPEN INTELLIGENCE TERMINAL (<code>src/ui/app.py</code>)</strong></td>
  </tr>
  <tr>
    <td width="55%" valign="top">
      <strong>Header Banner (Left)</strong><br/>
      <code>header.py</code> &mdash; Valence vector SVG identity, live pulsating status beacon
    </td>
    <td width="45%" valign="top">
      <strong>Pipeline Telemetry (Right)</strong><br/>
      <code>telemetry.py</code> &mdash; True pipeline run completion timestamp (<code>UPDATED HH:MM</code>)
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Quantitative Edge Marquee Banner</strong> (<code>header.py</code>)<br/>
      Auto-scrolling ticker strip highlighting CLM System-One latency, simplex calibration &amp; collapsible architecture notes
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Filter &amp; Control Toolbar</strong> (<code>toolbar.py</code>)<br/>
      5 aligned selectors: <code>Timeframe</code> &bull; <code>Market Region</code> &bull; <code>Index Ticker</code> &bull; <code>Timezone (UTC/IST/EST/GMT/JST)</code> &bull; <code>EMA Window</code>
    </td>
  </tr>
  <tr>
    <td width="35%" valign="top">
      <strong>KPI Stack (Left Column)</strong><br/>
      <code>analytics.py</code>
      <ul>
        <li>Aggregate Optimism (% + vector)</li>
        <li>Market Bias (Bull / Bear / Neut)</li>
        <li>Total News Volume</li>
        <li>Tracked Indices Coverage</li>
      </ul>
    </td>
    <td width="65%" valign="top">
      <strong>Multi-Index Sentiment Surface (Right Column)</strong><br/>
      <code>analytics.py</code>
      <ul>
        <li>Plotly overlapping translucent time-series area fills</li>
        <li>Thick Regional EMA trend overlay</li>
        <li>Embedded mini-index KPI tiles grid</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Dynamic Fragment-Isolated Live Intelligence Feed</strong> (<code>feed.py</code> &mdash; <code>@st.fragment</code>)<br/>
      Segmented sentiment pills (<code>ALL</code> / <code>BULLISH</code> / <code>BEARISH</code> / <code>NEUTRAL</code>) + responsive headline cards with directional badges, canonical fingerprints &amp; source links
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Public Out-of-Sample Forward Test Track Record &amp; Ledger</strong> (<code>ledger.py</code>)<br/>
      Micro-KPI Grid: <code>Adaptive Hit Rate %</code> (primary) &bull; <code>Base Hit Rate %</code> &bull; <code>Adaptive Lift</code> &bull; <code>Noise Rejected</code> &bull; <code>Whipsaws Avoided by &theta;_band</code>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Regulatory Disclosures Footer</strong> (<code>header.py</code>)<br/>
      Institutional research-only disclaimers &amp; data attribution notice
    </td>
  </tr>
</table>

### Key UI Engineering Highlights

| Feature | Implementation | User Benefit |
| :--- | :--- | :--- |
| **Partial Fragment Reactivity** | `@st.fragment` in [`feed.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ui/components/feed.py) | Filtering feed items by sentiment pill updates only the feed container—zero full-page reloads or chart redraws. |
| **True Run Freshness Badge** | `pipeline_runs` table via [`telemetry.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/database/telemetry.py) | Reports actual ingestion/scoring completion age rather than misleading browser refresh timestamps. |
| **Multi-Timezone Normalization** | [`toolbar.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ui/components/toolbar.py) | Instantly converts all charts, feed timestamps, and freshness pills across `UTC`, `IST`, `EST`, `GMT`, and `JST`. |
| **Adaptive Telemetry Spotlight** | [`ledger.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/ui/components/ledger.py) | Displays live out-of-sample hit rate, baseline comparison, quantitative lift, and whipsaw noise suppression. |

---

## 6. Dynamic Objective Knowledge Framework (OKF)

Macroeconomic policy regimes evolve continuously across central banks (**Federal Reserve, RBI, Bank of England, Bank of Japan**). Instead of hardcoding static prompts, Valence injects version-controlled regional knowledge priors directly from `knowledge/regions/<region>/`:

| Region | Macro Rules Priors | Constituents Registry | Primary Focus |
| :--- | :--- | :--- | :--- |
| **🇺🇸 United States** | [`us/macro.okf.md`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/us/macro.okf.md) | [`us/constituents.okf.json`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/us/constituents.okf.json) | Federal Reserve rates, US CPI/PCE, Treasury yields, USD dynamics, S&P 500 / NASDAQ |
| **🇮🇳 India** | [`india/macro.okf.md`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/india/macro.okf.md) | [`india/constituents.okf.json`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/india/constituents.okf.json) | RBI repo policy, domestic liquidity, food/fuel inflation, monsoon impact, Nifty 50 / Sensex |
| **🇬🇧 United Kingdom** | [`uk/macro.okf.md`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/uk/macro.okf.md) | [`uk/constituents.okf.json`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/uk/constituents.okf.json) | BoE MPC stance, Gilt yields, GBP exchange rates, FTSE 100 / FTSE 250 trends |
| **🇯🇵 Japan** | [`japan/macro.okf.md`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/japan/macro.okf.md) | [`japan/constituents.okf.json`](https://github.com/Shivam-Jha96/gsp/blob/master/knowledge/regions/japan/constituents.okf.json) | BoJ Yield Curve Control, rate normalization, JPY carry trades, Nikkei 225 / TOPIX |

### Autonomous Updaters & Safety Guardrails

- **Daily Macro Rules Updater ([`okf_updater.py`](https://github.com/Shivam-Jha96/gsp/blob/master/src/knowledge_engine/okf_updater.py))**:
  - Executes daily at `00:00 UTC` via [`.github/workflows/update_okf.yml`](https://github.com/Shivam-Jha96/gsp/blob/master/.github/workflows/update_okf.yml).
  - Queries central bank bulletins and macro releases, discovering active Gemini models via `client.models.list()` with tiered fallbacks (`gemini-3.8-flash` &rarr; `gemini-3.7-flash` &rarr; `gemini-3.5-flash-lite` &rarr; `gemini-3.5-flash`).
  - Enforces strict free-tier rate pacing (`MIN_REQUEST_INTERVAL = 6.0s`, `INTER_REGION_DELAY = 10.0s`) and `validate_macro_rule_diff()` integrity guards (rejecting payloads `< 200` chars or `> 35%` shrinkage) before `github-actions[bot]` commits verified rule updates to `master`.
- **Fortnightly Constituents Synchronizer ([`update_constituents.py`](https://github.com/Shivam-Jha96/gsp/blob/master/scripts/update_constituents.py))**:
  - Runs on the 1st and 15th of each month at `00:00 UTC` via [`.github/workflows/update_constituents.yml`](https://github.com/Shivam-Jha96/gsp/blob/master/.github/workflows/update_constituents.yml) to refresh index constituents and entity aliases.

---

## 7. Empirical Benchmarking & LLM Comparison

Valence includes an automated multi-tier evaluation suite ([`src/benchmark/`](https://github.com/Shivam-Jha96/gsp/tree/master/src/benchmark) &amp; [`scripts/run_benchmarks.py`](https://github.com/Shivam-Jha96/gsp/blob/master/scripts/run_benchmarks.py)) measuring accuracy, calibration, latency, and cost.

### 7.1 Head-to-Head Evaluation on the Macroeconomic Golden Dataset (500 Samples)

| Quantitative &amp; Operational Dimension | Valence System-One CLM *(Modal A10G)* | Generative LLMs *(GPT-4o / Gemini Flash)* | Loughran-McDonald Lexicon | Target | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Inference Latency (Warm API)** | **`180–350 ms`** *(< 500 ms pipeline)* | `1,200–2,500 ms` *(>4x slower)* | `< 0.1 ms` *(in-memory)* | `< 500 ms` | `PASS` |
| **Serverless Cold Boot** | **`15–30 s`** *(scale-to-zero GPU)* | None *(managed API)* | None *(in-process)* | Scale-to-zero | `PASS` |
| **Numerical Determinism** | **Deterministic ($\Delta \le 10^{-6}$)** | Stochastic *(sampling drift)* | 100% Bitwise Invariant | Reproducible | `PASS` |
| **Expected Calibration Error (ECE)** | **`0.0892`** *(calibrated simplex)* | `0.1333` *(overconfident)* | `0.0549` *(conservative)* | `< 0.10` | `PASS` |
| **Brier Calibration Score** | **`0.2034`** | `0.2452` | `0.2679` | `< 0.25` | `PASS` |
| **Macro F1 Score** | **`0.8380`** *(nuanced semantics)* | **`0.8545`** *(higher recall)* | `0.7884` *(rigid omissions)* | `> 0.80` | `PASS` |
| **Schema Parse Failure Rate** | **`0.00%`** *(direct choice vector)* | `1.8% – 3.2%` *(JSON drift)* | `0.00%` | `0.00%` | `PASS` |
| **Compute Cost / 10k Events** | **`~$0.15` active GPU** *(~$0.20 w/ boot)* | `~$1.50 – $3.50` *(frontier models)* | `$0.00` *(local CPU)* | `< $1.00` | `PASS` |
| **Out-of-Sample Track Record** | **Public Ledger** ([`forward_test_ledger.csv`](https://github.com/Shivam-Jha96/gsp/blob/master/reports/forward_test_ledger.csv)) | N/A | N/A | 90d / $N \ge 1,000$ | `ACTIVE (300 signals since Oct 7, 2026)` |

> [!TIP]
> **Forward Testing & Pre-Registration Protocol:** Preliminary synthetic backtest figures reported in early drafts were removed following quantitative review due to synthetic look-ahead artifacts. Directional predictive alpha and calibration are established exclusively via the append-only public forward-test ledger started on **October 7, 2026**.  
> **Target Horizon:** 90 trading days or $N \ge 1,000$ hourly signals ($N_{\text{eff}} \ge 250$ accounting for serial autocorrelation). Null hypothesis: $H_0: \text{Hit Rate} \le 50.0\%,\ \text{IC} \le 0.0$. Directional hit rate measures sentiment continuation across observation intervals ($\text{EMA}_{\text{sentiment}} \times \text{Next Raw} > 0$), while EOD equity index return correlation is evaluated as a decoupled research tier.

### 7.2 Why Contrastive System-One Outperforms Generative LLMs

1. **Cost-Efficient Batch Inference**: Autoregressive decoding consumes `1,200–2,500 ms` per call with linear KV-cache overhead. Valence scores multi-headline batches in `< 350 ms` warm latency, sustaining hourly macro tracking across 44+ feeds without permanent GPU spin-up.
2. **True Probabilistic Simplex Geometry**: Generative LLMs cluster around subjective prompted scalars (`"confidence": 0.80`). Valence projects directly onto $\Delta^2$, producing mathematically calibrated relative spread $S_{\text{rel}}$.
3. **Endogenous Neutral Damping ($M$)**: Generative models routinely over-react to consensus releases. Valence's attenuation factor $M = |S_{\text{rel}}| \times (1.0 - 0.5 \times P_{\text{neut}})$ suppresses routine macro prints inside the adaptive deadband.
4. **Bitwise-Tight Reproducibility**: Eliminates temperature sampling variance—repeated evaluations over identical payloads remain invariant within floating-point epsilon ($\sigma < 10^{-6}$).

---

## 8. Production Operations & Resiliency Matrix

| Service / Layer | Provider | Typical SLA | Failure Mode | Auto-Recovery Mechanism | Operational Caveat |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CLM Inference** | Modal Labs (A10G) | `99.9%` | Cold-boot latency / container timeout | ASGI mount bypasses TCP proxy; graceful fallback to Neutral (`0.0`) on timeout. | Free Starter tier (`$30/mo`) yields ~27 A10G GPU-hours; scale-to-zero keeps per-run time `< 2 min`. |
| **Relational DB** | Supabase (AWS) | `99.95%` | PgBouncer idle connection dropout | `ThreadedConnectionPool` with pre-checkout `_is_alive()` ping and 2-attempt UI retry loop. | Free-tier DB pauses after 7 days of inactivity; scheduled pipeline cron prevents auto-pause. |
| **Knowledge Cron** | Google GenAI | `99.9%` | `HTTP 429` quota or `HTTP 503` overload | Mandatory `>= 6.0s` pacing + automatic failover across discovered Flash models. | Gemini model IDs retire periodically; dynamic `models.list()` discovery mitigates 404 drift. |
| **Ingestion** | GitHub Actions | `99.9%` | Regional RSS feed timeout | Async `aiohttp` timeout guards (`10s`); skips failing feed without halting healthy channels. | Free runner cron triggers experience `5–20 min` scheduling jitter during peak UTC hours. |
| **Execution Engine** | Alpaca API | `99.95%` | Outside-hours rejection | Execution disabled in research MVP (`ENABLE_TRADE_EXECUTION=false`); stances logged to CSV ledger. | Paper trading fills are simulated without market impact or non-US equity routing. |

---

## 9. Regulatory Disclaimers & Data Terms

> [!CAUTION]
> **Financial & Research Disclaimer:** **Valence is an open-source educational and quantitative macroeconomic research terminal.**
> - It does **not** constitute financial, investment, legal, or tax advice.
> - It does **not** issue trading recommendations or research analyst reports under **SEBI**, **SEC**, **FCA**, or any other financial regulatory authority.
> - Simulated execution is strictly confined to **Alpaca Paper Trading** (currently locked in research MVP mode). Never commit real capital solely on the basis of sentiment scores or directional stances generated by this platform.

### Data Licensing & Redistribution Notice

- Regional news feeds ingested via Google News RSS are accessed strictly for non-commercial academic research, open-source testing, and prototyping demonstrations under standard fair-use parameters.
- For commercial deployments, substitute or supplement feeds with authorized publisher APIs, direct central bank RSS bulletins (Federal Reserve, RBI, Bank of England, Bank of Japan), or licensable open data initiatives (e.g., GDELT).

---

### Companion Documentation & Resources

| Resource | Description |
| :--- | :--- |
| 🚀 [**Valence Live Terminal**](https://valence.streamlit.app/) | Interactive dark-mode macroeconomic sentiment dashboard |
| 📘 [**Project README**](https://github.com/Shivam-Jha96/gsp/blob/master/README.md) | Quickstart setup, repository structure &amp; environment guide |
| 📐 [**Sentiment Math Proofs**](https://github.com/Shivam-Jha96/gsp/blob/master/docs/sentiment_math.md) | Formal derivations, softmax geometry &amp; worked numerical examples |
| 🏛️ [**Architecture &amp; Workflow**](https://github.com/Shivam-Jha96/gsp/blob/master/docs/architecture_and_workflow.md) | Deep layer-by-layer specifications &amp; operational runbooks |
| 📊 [**Benchmark Report**](https://github.com/Shivam-Jha96/gsp/blob/master/reports/benchmark_report.md) | Automated 4-tier quantitative evaluation summary |
| 📒 [**Forward Test Ledger**](https://github.com/Shivam-Jha96/gsp/blob/master/reports/forward_test_ledger.csv) | Append-only public out-of-sample signal record |

<p align="center">
  <sub>Valence Technical Wiki &bull; Version 2.9.0 &bull; Maintained for Open-Source Quantitative Research</sub>
</p>
