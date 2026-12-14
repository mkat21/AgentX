"""Generates the self-contained, theme-adaptive HTML analytics dashboard from VideoRecords."""

from __future__ import annotations

import json
from pathlib import Path

from .models import VideoRecord


def _serialize_records(records: list[VideoRecord]) -> str:
    rows = []
    for v in records:
        rows.append(
            {
                "id": v.video_id,
                "t": v.title,
                "c": v.channel,
                "subs": v.channel_subscribers,
                "out": v.outlier_score,
                "d": v.upload_date or "",
                "s": v.duration_seconds,
                "sh": 1 if v.is_short else 0,
                "v": v.views,
                "vel": round(v.views_per_day) if v.views_per_day is not None else 0,
                "l": v.likes or 0,
                "lp": v.like_ratio_pct or 0,
                "cm": v.comments,
                "cmp": v.comment_ratio_pct,
                "st": v.art_style,
                "stl": v.art_style_label,
                "tl": v.detected_ai_tools,
                "ar": v.storyline.narrative_archetype if v.storyline else "",
                "sm": v.storyline.summary if v.storyline else "",
                "ser": 1 if (v.storyline and v.storyline.is_series) else 0,
                "el": round(v.earnings.estimated_low_usd) if v.earnings else 0,
                "em": round(v.earnings.estimated_mid_usd) if v.earnings else 0,
                "eh": round(v.earnings.estimated_high_usd) if v.earnings else 0,
                "rpm": v.earnings.rpm_mid_usd if v.earnings else 0,
                "roi": round(v.earnings.usd_per_minute) if (v.earnings and v.earnings.usd_per_minute is not None) else None,
                "lang": v.language,
                "lt": v.language_tier,
            }
        )
    # Escape </script> defensively when embedding JSON into HTML
    return json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")


def render_dashboard_html(records: list[VideoRecord]) -> str:
    """Render a self-contained, zero-fluff interactive HTML analytics dashboard."""
    data_json = _serialize_records(records)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AgentX — 500K+ YouTube AI Video Intelligence Dashboard</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <div class="max-w-[1440px] mx-auto px-3 sm:px-6 py-4 sm:py-6 space-y-4">

    <!-- Header -->
    <header class="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-[var(--border)]">
      <div class="min-w-0">
        <h1 class="text-lg sm:text-xl font-semibold tracking-tight">YouTube AI Video Intelligence (500K+ Views)</h1>
        <p class="text-xs text-[var(--muted-foreground)] mt-0.5">{len(records)} verified AI videos · Outlier Score · Comments % · $/Min ROI · Language-Tier RPM · Storyline Summaries</p>
      </div>
      <div class="flex items-center gap-2">
        <button id="toggleFiltersBtn" class="sm:hidden px-2.5 py-1.5 text-xs rounded-md bg-[var(--card)] border border-[var(--border)] text-[var(--foreground)]">Filters</button>
        <button id="resetBtn" class="px-2.5 py-1.5 text-xs rounded-md bg-[var(--card)] border border-[var(--border)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] transition">Reset</button>
      </div>
    </header>

    <!-- KPI Strip -->
    <section id="kpiStrip" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5"></section>

    <!-- Filter Bar -->
    <section id="filterPanel" class="hidden sm:block bg-[var(--card)] border border-[var(--border)] rounded-lg p-3">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-2.5 text-xs">
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Art Style</span>
          <select id="styleFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]"></select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Format</span>
          <select id="formatFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="all">All Formats</option>
            <option value="long">Long-form (&gt;60s)</option>
            <option value="short">Shorts (&le;60s)</option>
            <option value="series">Serialized (Ep/Part)</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Language Tier</span>
          <select id="langFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="all">All Languages</option>
            <option value="tier1_en">Tier-1 (EN/JP/KR/DE)</option>
            <option value="tier2_global">Tier-2 Global</option>
            <option value="tier3_regional">Tier-3 Regional</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Min Views</span>
          <select id="minViewsFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="500000">500K+</option>
            <option value="1000000">1M+</option>
            <option value="2000000">2M+</option>
            <option value="4000000">4M+</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Sort By</span>
          <select id="sortFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="views">Views (High → Low)</option>
            <option value="outlier">Outlier Score (Views/Subs)</option>
            <option value="earn">Est. Earnings (High → Low)</option>
            <option value="roi">$/Min Generated (ROI)</option>
            <option value="velocity">Views / Day Velocity</option>
            <option value="likePct">Like Engagement %</option>
            <option value="commentPct">Comment Ratio %</option>
            <option value="date">Newest Upload</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Search</span>
          <input id="searchInput" type="text" placeholder="Title, channel, storyline, tool..." class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)] placeholder:text-[var(--placeholder)]" />
        </label>
      </div>
    </section>

    <!-- Charts Grid -->
    <section class="grid grid-cols-1 lg:grid-cols-2 gap-3">
      <!-- Art Style Breakdown -->
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg p-3.5 min-w-0">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <h2 class="text-sm font-semibold">Art Style Performance</h2>
            <p class="text-xs text-[var(--muted-foreground)]">Click any bar to filter</p>
          </div>
          <div class="flex items-center gap-1 text-xs overflow-x-auto whitespace-nowrap" id="metricTabs">
            <button data-metric="earn" class="metric-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--primary)] text-[var(--primary-foreground)]">Earnings</button>
            <button data-metric="views" class="metric-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Views</button>
            <button data-metric="outlier" class="metric-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Avg Outlier</button>
            <button data-metric="roi" class="metric-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Avg $/Min</button>
            <button data-metric="likePct" class="metric-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Like %</button>
          </div>
        </div>
        <div id="styleBars" class="space-y-2"></div>
      </div>

      <!-- Opportunity Matrix Scatter -->
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg p-3.5 min-w-0 flex flex-col">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
          <div>
            <h2 class="text-sm font-semibold">Opportunity Matrix</h2>
            <p class="text-xs text-[var(--muted-foreground)]">Bubble size = Est. Earnings · Click dot to inspect</p>
          </div>
          <div class="flex items-center gap-1 text-xs" id="scatterAxisTabs">
            <button data-y="lp" class="axis-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--primary)] text-[var(--primary-foreground)]">Y: Like %</button>
            <button data-y="out" class="axis-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Y: Outlier (x)</button>
            <button data-y="cmp" class="axis-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Y: Comment %</button>
          </div>
        </div>
        <div id="scatterWrap" class="w-full overflow-x-auto flex-1 flex items-center"></div>
      </div>
    </section>

    <!-- Inspector Drawer -->
    <section id="inspector" class="hidden bg-[var(--card)] border border-[var(--primary)] rounded-lg p-4 space-y-3"></section>

    <!-- Data Table with Storyline Summary Column -->
    <section class="bg-[var(--card)] border border-[var(--border)] rounded-lg overflow-hidden">
      <div class="flex items-center justify-between px-3.5 py-2.5 border-b border-[var(--border)]">
        <h2 class="text-sm font-semibold">Videos (<span id="tableCount">0</span>)</h2>
        <span class="text-xs text-[var(--muted-foreground)]">Click any row for full metrics &amp; reverse-engineering skill</span>
      </div>
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-xs">
          <thead>
            <tr class="border-b border-[var(--border)] text-[var(--muted-foreground)] bg-[var(--background)]">
              <th class="py-2 px-3 font-medium">Video / Channel</th>
              <th class="py-2 px-2 font-medium">Art Style</th>
              <th class="py-2 px-2.5 font-medium min-w-[240px]">Storyline Summary</th>
              <th class="py-2 px-2 font-medium text-right">Views</th>
              <th class="py-2 px-2 font-medium text-right">Outlier</th>
              <th class="py-2 px-2 font-medium text-right">Likes (%)</th>
              <th class="py-2 px-2 font-medium text-right">Comments (%)</th>
              <th class="py-2 px-2 font-medium text-right">Est. Mid</th>
              <th class="py-2 px-2 font-medium text-right">$/Min</th>
              <th class="py-2 px-2 font-medium">Lang</th>
            </tr>
          </thead>
          <tbody id="videoTbody" class="divide-y divide-[var(--border)]"></tbody>
        </table>
      </div>
    </section>
  </div>

  <script>
    const VIDEOS = {data_json};
    const CHART_COLORS = [
      'var(--chart-1)', 'var(--chart-2)', 'var(--chart-3)',
      'var(--chart-4)', 'var(--chart-5)', 'var(--chart-6)'
    ];
    const STYLE_LIST = [...new Map(VIDEOS.map(v => [v.st, v.stl])).entries()];
    const STYLE_COLOR = Object.fromEntries(STYLE_LIST.map(([slug], i) => [slug, CHART_COLORS[i % CHART_COLORS.length]]));

    const state = {{ style: 'all', format: 'all', lang: 'all', minViews: 500000, sort: 'views', q: '', metric: 'earn', scatterY: 'lp', selectedId: null }};

    const fmtNum = n => n == null ? '—' : (n >= 1e6 ? (n/1e6).toFixed(2)+'M' : n >= 1e3 ? (n/1e3).toFixed(1)+'K' : String(n));
    const fmtUsd = n => n == null ? '—' : '$' + Math.round(n).toLocaleString('en-US');
    const fmtOut = n => n == null ? '—' : (n >= 100 ? Math.round(n)+'x' : n.toFixed(1)+'x');
    const fmtDur = (s, sh) => sh ? `Short (${{s}}s)` : (s > 0 ? `${{Math.floor(s/60)}}m${{String(s%60).padStart(2,'0')}}s` : 'Long');
    const fmtDate = d => d && d.length === 8 ? `${{d.slice(0,4)}}-${{d.slice(4,6)}}-${{d.slice(6,8)}}` : '—';
    const esc = s => String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

    const styleSel = document.getElementById('styleFilter');
    styleSel.innerHTML = `<option value="all">All Art Styles (${{VIDEOS.length}})</option>` +
      STYLE_LIST.map(([slug, label]) => {{
        const cnt = VIDEOS.filter(v => v.st === slug).length;
        return `<option value="${{slug}}">${{esc(label)}} (${{cnt}})</option>`;
      }}).join('');

    function getFiltered() {{
      const q = state.q.trim().toLowerCase();
      let list = VIDEOS.filter(v => {{
        if (state.style !== 'all' && v.st !== state.style) return false;
        if (state.format === 'short' && !v.sh) return false;
        if (state.format === 'long' && v.sh) return false;
        if (state.format === 'series' && !v.ser) return false;
        if (state.lang !== 'all' && v.lt !== state.lang) return false;
        if (v.v < state.minViews) return false;
        if (q) {{
          const hay = `${{v.t}} ${{v.c}} ${{v.stl}} ${{v.ar}} ${{v.sm}} ${{v.tl.join(' ')}} ${{v.lang}}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      const sorters = {{
        views: (a, b) => b.v - a.v,
        outlier: (a, b) => (b.out ?? -1) - (a.out ?? -1),
        earn: (a, b) => b.em - a.em,
        roi: (a, b) => (b.roi ?? -1) - (a.roi ?? -1),
        velocity: (a, b) => b.vel - a.vel,
        likePct: (a, b) => b.lp - a.lp,
        commentPct: (a, b) => (b.cmp ?? -1) - (a.cmp ?? -1),
        date: (a, b) => (b.d || '').localeCompare(a.d || ''),
      }};
      return list.sort(sorters[state.sort] || sorters.views);
    }}

    function median(arr) {{
      if (!arr.length) return null;
      const s = [...arr].sort((a, b) => a - b);
      return s[Math.floor(s.length / 2)];
    }}

    function renderKPIs(rows) {{
      const totalViews = rows.reduce((s, r) => s + r.v, 0);
      const totalLow = rows.reduce((s, r) => s + r.el, 0);
      const totalMid = rows.reduce((s, r) => s + r.em, 0);
      const totalHigh = rows.reduce((s, r) => s + r.eh, 0);
      const medOut = median(rows.map(r => r.out).filter(x => x != null));
      const medRoi = median(rows.map(r => r.roi).filter(x => x != null));
      const medLp = median(rows.map(r => r.lp));
      const medCmp = median(rows.map(r => r.cmp).filter(x => x != null));
      const avgRpm = totalViews > 0 ? (totalMid / (totalViews / 1000)) : 0;

      const cards = [
        {{ k: 'Qualifying Videos', v: rows.length, sub: `${{rows.filter(r=>!r.sh).length}} long · ${{rows.filter(r=>r.sh).length}} shorts` }},
        {{ k: 'Total Views', v: fmtNum(totalViews), sub: rows.length ? `Avg ${{fmtNum(Math.round(totalViews/rows.length))}}/vid` : '—' }},
        {{ k: 'Est. AdSense (Mid)', v: fmtUsd(totalMid), sub: `${{fmtUsd(totalLow)}} – ${{fmtUsd(totalHigh)}}` }},
        {{ k: 'Median Outlier', v: fmtOut(medOut), sub: 'Views ÷ channel subs' }},
        {{ k: 'Median $/Min ROI', v: medRoi != null ? fmtUsd(medRoi) + '/m' : '—', sub: `Weighted RPM: $${{avgRpm.toFixed(2)}}` }},
        {{ k: 'Median Engagement', v: medLp != null ? `${{medLp.toFixed(2)}}%` : '—', sub: `Comments: ${{medCmp != null ? medCmp.toFixed(3)+'%' : '—'}}` }},
      ];
      document.getElementById('kpiStrip').innerHTML = cards.map(c => `
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg px-3 py-2.5 min-w-0">
          <div class="text-xs text-[var(--muted-foreground)] truncate">${{c.k}}</div>
          <div class="text-lg font-semibold tabular-nums mt-0.5 truncate">${{c.v}}</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-0.5 truncate">${{c.sub}}</div>
        </div>
      `).join('');
    }}

    function renderStyleBars(rows) {{
      const byStyle = new Map();
      for (const [slug, label] of STYLE_LIST) byStyle.set(slug, {{ slug, label, count: 0, views: 0, earn: 0, lpSum: 0, outVals: [], roiVals: [] }});
      for (const r of rows) {{
        const g = byStyle.get(r.st);
        g.count++; g.views += r.v; g.earn += r.em; g.lpSum += r.lp;
        if (r.out != null) g.outVals.push(r.out);
        if (r.roi != null) g.roiVals.push(r.roi);
      }}
      const items = [...byStyle.values()].filter(g => g.count > 0).map(g => ({{
        ...g,
        likePct: g.lpSum / g.count,
        outlier: g.outVals.length ? g.outVals.reduce((a,b)=>a+b,0)/g.outVals.length : 0,
        roi: g.roiVals.length ? g.roiVals.reduce((a,b)=>a+b,0)/g.roiVals.length : 0,
      }}));
      const m = state.metric;
      items.sort((a, b) => b[m] - a[m]);
      const maxVal = Math.max(1, ...items.map(i => i[m]));

      document.getElementById('styleBars').innerHTML = items.length ? items.map(g => {{
        const pct = Math.max(3, Math.round((g[m] / maxVal) * 100));
        const valText = m === 'earn' ? fmtUsd(g.earn)
          : m === 'views' ? fmtNum(g.views)
          : m === 'outlier' ? fmtOut(g.outlier)
          : m === 'roi' ? fmtUsd(g.roi) + '/m'
          : g.likePct.toFixed(2) + '%';
        const active = state.style === g.slug;
        return `
          <button data-style="${{g.slug}}" class="style-bar-btn w-full text-left group rounded px-1.5 py-1 transition ${{active ? 'ring-1 ring-[var(--primary)] bg-[var(--background)]' : 'hover:bg-[var(--background)]'}}">
            <div class="flex items-center justify-between text-xs mb-1 gap-2">
              <span class="truncate font-medium">${{esc(g.label)}} <span class="text-[var(--muted-foreground)] font-normal">(${{g.count}})</span></span>
              <span class="font-mono tabular-nums shrink-0">${{valText}}</span>
            </div>
            <div class="w-full h-2 rounded-full bg-[var(--background)] overflow-hidden border border-[var(--border)]">
              <div class="h-full rounded-full transition-all" style="width:${{pct}}%; background:${{STYLE_COLOR[g.slug]}}"></div>
            </div>
          </button>
        `;
      }}).join('') : `<div class="text-xs text-[var(--muted-foreground)] py-6 text-center">No matching videos.</div>`;

      document.querySelectorAll('.style-bar-btn').forEach(btn => {{
        btn.onclick = () => {{
          const s = btn.dataset.style;
          state.style = (state.style === s) ? 'all' : s;
          styleSel.value = state.style;
          render();
        }};
      }});
    }}

    function renderScatter(rows) {{
      const yKey = state.scatterY;
      const plotted = rows.filter(r => r[yKey] != null);
      const W = 520, H = 250, padL = 48, padR = 16, padT = 14, padB = 30;
      const minLogV = Math.log10(450000);
      const maxLogV = Math.log10(Math.max(20000000, ...plotted.map(r => r.v * 1.15)));
      const maxEarn = Math.max(1000, ...plotted.map(r => r.em));

      const isLogY = (yKey === 'out');
      const maxY = Math.max(yKey === 'cmp' ? 0.2 : (yKey === 'out' ? 50 : 4), ...plotted.map(r => (r[yKey] || 0) * 1.12));
      const xOf = v => padL + ((Math.log10(Math.max(450000, v)) - minLogV) / (maxLogV - minLogV)) * (W - padL - padR);
      const yOf = val => {{
        if (isLogY) {{
          const lv = Math.log10(Math.max(0.5, val || 0.5));
          const minL = Math.log10(0.5), maxL = Math.log10(Math.max(10, maxY));
          return (H - padB) - ((lv - minL) / (maxL - minL)) * (H - padT - padB);
        }}
        return (H - padB) - ((val || 0) / maxY) * (H - padT - padB);
      }};
      const rOf = em => 4.5 + Math.sqrt(Math.max(0, em) / maxEarn) * 12;

      const xTicks = [500000, 1000000, 2000000, 5000000, 15000000].filter(t => Math.log10(t) <= maxLogV);
      const yTicks = isLogY
        ? [1, 5, 25, 100, 500].filter(t => t <= maxY * 1.1)
        : (yKey === 'cmp' ? [0, 0.1, 0.2, 0.4, 0.6].filter(t => t <= maxY) : [0, 2, 4, 6, 8].filter(t => t <= maxY));

      const fmtY = t => isLogY ? `${{t}}x` : `${{t}}%`;
      const grid = [
        ...xTicks.map(t => `<line x1="${{xOf(t)}}" y1="${{padT}}" x2="${{xOf(t)}}" y2="${{H-padB}}" stroke="var(--border)" stroke-dasharray="2 3" />
          <text x="${{xOf(t)}}" y="${{H-10}}" text-anchor="middle" fill="var(--muted-foreground)" font-size="12">${{fmtNum(t)}}</text>`),
        ...yTicks.map(t => `<line x1="${{padL}}" y1="${{yOf(t)}}" x2="${{W-padR}}" y2="${{yOf(t)}}" stroke="var(--border)" stroke-dasharray="2 3" />
          <text x="${{padL-6}}" y="${{yOf(t)+4}}" text-anchor="end" fill="var(--muted-foreground)" font-size="12">${{fmtY(t)}}</text>`)
      ].join('');

      const dots = plotted.map(r => {{
        const cx = xOf(r.v).toFixed(1), cy = yOf(r[yKey]).toFixed(1), rad = rOf(r.em).toFixed(1);
        const sel = state.selectedId === r.id;
        return `<circle data-id="${{r.id}}" cx="${{cx}}" cy="${{cy}}" r="${{rad}}" fill="${{STYLE_COLOR[r.st]}}" fill-opacity="${{sel ? 0.95 : 0.72}}" stroke="${{sel ? 'var(--foreground)' : 'var(--card)'}}" stroke-width="${{sel ? 2 : 1}}" class="scatter-dot cursor-pointer"><title>${{esc(r.t)}} · ${{fmtNum(r.v)}} views · Outlier ${{fmtOut(r.out)}} · ${{fmtUsd(r.em)}}</title></circle>`;
      }}).join('');

      document.getElementById('scatterWrap').innerHTML = `
        <svg viewBox="0 0 ${{W}} ${{H}}" class="w-full min-w-[340px] h-auto select-none">
          ${{grid}}
          <line x1="${{padL}}" y1="${{H-padB}}" x2="${{W-padR}}" y2="${{H-padB}}" stroke="var(--border)" />
          <line x1="${{padL}}" y1="${{padT}}" x2="${{padL}}" y2="${{H-padB}}" stroke="var(--border)" />
          ${{dots}}
        </svg>
      `;
      document.querySelectorAll('.scatter-dot').forEach(el => {{
        el.onclick = () => {{ state.selectedId = el.dataset.id; render(); }};
      }});
    }}

    function renderInspector() {{
      const box = document.getElementById('inspector');
      const v = VIDEOS.find(x => x.id === state.selectedId);
      if (!v) {{ box.classList.add('hidden'); return; }}
      box.classList.remove('hidden');
      box.innerHTML = `
        <div class="flex flex-wrap items-start justify-between gap-2">
          <div class="min-w-0">
            <div class="flex flex-wrap items-center gap-2 text-xs text-[var(--muted-foreground)]">
              <span class="inline-block w-2.5 h-2.5 rounded-full" style="background:${{STYLE_COLOR[v.st]}}"></span>
              <span>${{esc(v.stl)}}</span>
              <span>·</span>
              <span>${{esc(v.c)}} (${{v.subs ? fmtNum(v.subs)+' subs' : 'subs N/A'}})</span>
              <span>·</span>
              <span>${{fmtDate(v.d)}} · ${{v.lang.toUpperCase()}} (${{v.lt}})</span>
              ${{v.ser ? '<span class="px-1.5 py-0.5 rounded bg-[var(--background)] border border-[var(--border)]">Series</span>' : ''}}
            </div>
            <h3 class="text-sm sm:text-base font-semibold mt-1">${{esc(v.t)}}</h3>
          </div>
          <div class="flex items-center gap-2 shrink-0">
            <a href="https://www.youtube.com/watch?v=${{v.id}}" target="_blank" rel="noopener" class="px-2.5 py-1 text-xs rounded bg-[var(--primary)] text-[var(--primary-foreground)] font-medium">Open YouTube ↗</a>
            <button id="closeInspector" class="px-2 py-1 text-xs rounded border border-[var(--border)] text-[var(--muted-foreground)] hover:text-[var(--foreground)]">Close</button>
          </div>
        </div>
        <div class="grid grid-cols-2 sm:grid-cols-6 gap-2 text-xs">
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Views / Velocity</div><div class="font-semibold tabular-nums mt-0.5">${{fmtNum(v.v)}} · ${{fmtNum(v.vel)}}/d</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Outlier Score</div><div class="font-semibold tabular-nums mt-0.5">${{fmtOut(v.out)}}</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Likes (%)</div><div class="font-semibold tabular-nums mt-0.5">${{fmtNum(v.l)}} (${{v.lp}}%)</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Comments (%)</div><div class="font-semibold tabular-nums mt-0.5">${{v.cm != null ? fmtNum(v.cm)+' ('+v.cmp+'%)' : '—'}}</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Est. Earnings</div><div class="font-semibold tabular-nums mt-0.5">${{fmtUsd(v.em)}} <span class="font-normal text-[var(--muted-foreground)]">(${{fmtUsd(v.el)}}–${{fmtUsd(v.eh)}})</span></div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">$/Min ROI · RPM</div><div class="font-semibold tabular-nums mt-0.5">${{v.roi != null ? fmtUsd(v.roi)+'/m' : '—'}} · $${{v.rpm}}</div></div>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs pt-1">
          <div class="md:col-span-2 space-y-1">
            <div class="text-[var(--muted-foreground)] font-medium">Storyline Summary (${{esc(v.ar)}})</div>
            <p class="leading-relaxed">${{esc(v.sm)}}</p>
          </div>
          <div class="space-y-1.5">
            <div><span class="text-[var(--muted-foreground)]">Detected Tools:</span> <span class="font-medium">${{v.tl.length ? esc(v.tl.join(', ')) : 'Unstated (use visual forensics)'}}</span></div>
            <div><span class="text-[var(--muted-foreground)]">RE Skill:</span> <code class="px-1.5 py-0.5 rounded bg-[var(--background)] border border-[var(--border)] text-[var(--code-foreground)]">.agents/skills/re-style-${{v.st}}/SKILL.md</code></div>
          </div>
        </div>
      `;
      document.getElementById('closeInspector').onclick = () => {{ state.selectedId = null; render(); }};
    }}

    function renderTable(rows) {{
      document.getElementById('tableCount').textContent = rows.length;
      document.getElementById('videoTbody').innerHTML = rows.length ? rows.map(r => {{
        const sel = state.selectedId === r.id;
        return `
          <tr data-id="${{r.id}}" class="video-row cursor-pointer align-top transition ${{sel ? 'bg-[var(--background)]' : 'hover:bg-[var(--background)]'}}">
            <td class="py-2 px-3 max-w-[240px]">
              <div class="font-medium leading-snug line-clamp-2">${{esc(r.t)}}</div>
              <div class="text-[var(--muted-foreground)] truncate mt-0.5">${{esc(r.c)}} · ${{fmtDur(r.s, r.sh)}} · ${{fmtDate(r.d)}}</div>
            </td>
            <td class="py-2 px-2 whitespace-nowrap">
              <span class="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full border border-[var(--border)] bg-[var(--background)]">
                <span class="w-2 h-2 rounded-full" style="background:${{STYLE_COLOR[r.st]}}"></span>
                <span>${{r.st}}</span>
              </span>
              <div class="text-[var(--muted-foreground)] mt-1 truncate max-w-[155px]">${{esc(r.ar)}}</div>
            </td>
            <td class="py-2 px-2.5 max-w-[300px]">
              <p class="leading-snug text-[var(--foreground)] line-clamp-3">${{esc(r.sm)}}</p>
            </td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div class="font-medium">${{fmtNum(r.v)}}</div>
              <div class="text-[var(--muted-foreground)]">${{fmtNum(r.vel)}}/d</div>
            </td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div class="font-medium">${{fmtOut(r.out)}}</div>
              <div class="text-[var(--muted-foreground)]">${{r.subs ? fmtNum(r.subs)+' sub' : '—'}}</div>
            </td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div>${{fmtNum(r.l)}}</div>
              <div class="text-[var(--muted-foreground)]">${{r.lp}}%</div>
            </td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div>${{r.cm != null ? fmtNum(r.cm) : '—'}}</div>
              <div class="text-[var(--muted-foreground)]">${{r.cmp != null ? r.cmp+'%' : '—'}}</div>
            </td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap font-medium">${{fmtUsd(r.em)}}</td>
            <td class="py-2 px-2 text-right font-mono tabular-nums whitespace-nowrap text-[var(--muted-foreground)]">${{r.roi != null ? fmtUsd(r.roi)+'/m' : '—'}}</td>
            <td class="py-2 px-2 whitespace-nowrap uppercase font-mono text-[var(--muted-foreground)]">${{esc(r.lang)}}</td>
          </tr>
        `;
      }}).join('') : `<tr><td colspan="10" class="py-8 text-center text-[var(--muted-foreground)]">No videos match the current filters.</td></tr>`;

      document.querySelectorAll('.video-row').forEach(tr => {{
        tr.onclick = () => {{
          state.selectedId = (state.selectedId === tr.dataset.id) ? null : tr.dataset.id;
          render();
          if (state.selectedId) document.getElementById('inspector').scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
        }};
      }});
    }}

    function render() {{
      const rows = getFiltered();
      renderKPIs(rows);
      renderStyleBars(rows);
      renderScatter(rows);
      renderInspector();
      renderTable(rows);
    }}

    styleSel.onchange = e => {{ state.style = e.target.value; render(); }};
    document.getElementById('formatFilter').onchange = e => {{ state.format = e.target.value; render(); }};
    document.getElementById('langFilter').onchange = e => {{ state.lang = e.target.value; render(); }};
    document.getElementById('minViewsFilter').onchange = e => {{ state.minViews = Number(e.target.value); render(); }};
    document.getElementById('sortFilter').onchange = e => {{ state.sort = e.target.value; render(); }};
    document.getElementById('searchInput').oninput = e => {{ state.q = e.target.value; render(); }};
    document.getElementById('toggleFiltersBtn').onclick = () => document.getElementById('filterPanel').classList.toggle('hidden');
    document.getElementById('resetBtn').onclick = () => {{
      Object.assign(state, {{ style: 'all', format: 'all', lang: 'all', minViews: 500000, sort: 'views', q: '', selectedId: null }});
      styleSel.value = 'all';
      document.getElementById('formatFilter').value = 'all';
      document.getElementById('langFilter').value = 'all';
      document.getElementById('minViewsFilter').value = '500000';
      document.getElementById('sortFilter').value = 'views';
      document.getElementById('searchInput').value = '';
      render();
    }};
    document.querySelectorAll('.metric-tab').forEach(btn => {{
      btn.onclick = () => {{
        state.metric = btn.dataset.metric;
        document.querySelectorAll('.metric-tab').forEach(b => {{
          const active = b.dataset.metric === state.metric;
          b.className = `metric-tab px-2 py-1 rounded border border-[var(--border)] ${{active ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]'}}`;
        }});
        render();
      }};
    }});
    document.querySelectorAll('.axis-tab').forEach(btn => {{
      btn.onclick = () => {{
        state.scatterY = btn.dataset.y;
        document.querySelectorAll('.axis-tab').forEach(b => {{
          const active = b.dataset.y === state.scatterY;
          b.className = `axis-tab px-2 py-1 rounded border border-[var(--border)] ${{active ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]'}}`;
        }});
        render();
      }};
    }});

    render();
  </script>
</body>
</html>
"""


def export_dashboard_html(records: list[VideoRecord], path: Path) -> Path:
    """Write the interactive HTML dashboard to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_dashboard_html(records), encoding="utf-8")
    return path
