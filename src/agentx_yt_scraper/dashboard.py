"""Generates the Channel-First Booming AI Revenue & Replication Dashboard."""

from __future__ import annotations

import json
from pathlib import Path

from .channels import ChannelProfile
from .models import VideoRecord


def _serialize_channels(channels: list[ChannelProfile]) -> str:
    rows = []
    for c in channels:
        rows.append(
            {
                "id": c.channel_id,
                "name": c.channel_name,
                "url": c.channel_url,
                "subs": c.subscribers,
                "lang": c.language,
                "lt": c.language_tier,
                "n": c.recent_videos_analyzed,
                "tv": c.total_recent_views,
                "av": c.avg_views_per_video,
                "h500": c.hits_500k_count,
                "hr": c.hit_rate_500k_pct,
                "dur": c.median_duration_minutes,
                "rl": round(c.est_recent_revenue_low_usd),
                "rm": round(c.est_recent_revenue_mid_usd),
                "rh": round(c.est_recent_revenue_high_usd),
                "apv": round(c.avg_revenue_per_video_usd),
                "mo": round(c.est_monthly_revenue_usd),
                "st": c.dominant_art_style,
                "stl": c.dominant_art_style_label,
                "sc": c.style_consistency_pct,
                "ct": c.content_type,
                "rf": c.replication_formula,
                "bs": c.booming_status,
                "sc_b": c.booming_score,
                "last": c.latest_known_upload,
                "tl": c.detected_tools,
                "sk": c.re_skill_path,
                "ps": c.prompt_skeleton,
                "tc": c.typical_toolchain,
                "top": [
                    {
                        "id": v.video_id,
                        "t": v.title,
                        "v": v.views,
                        "d": v.duration_seconds,
                        "usd": round(v.estimated_mid_usd),
                    }
                    for v in c.top_videos
                ],
            }
        )
    return json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")


def render_dashboard_html(
    records: list[VideoRecord] | None = None,
    channels: list[ChannelProfile] | None = None,
) -> str:
    """Render a channel-first Booming Revenue & Replication HTML dashboard."""
    channels = channels or []
    channels_json = _serialize_channels(channels)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AgentX — Booming AI YouTube Channels &amp; Replication Playbook</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <div class="max-w-[1440px] mx-auto px-3 sm:px-6 py-4 sm:py-6 space-y-4">

    <!-- Header -->
    <header class="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-[var(--border)]">
      <div class="min-w-0">
        <h1 class="text-lg sm:text-xl font-semibold tracking-tight">Booming AI YouTube Channels — Revenue &amp; Replication Playbook</h1>
        <p class="text-xs text-[var(--muted-foreground)] mt-0.5">{len(channels)} AI channels profiled from recent 15-video catalogs · Ranked by active monthly revenue, 500K+ hit rate &amp; replicability</p>
      </div>
      <div class="flex items-center gap-2">
        <button id="toggleFiltersBtn" class="sm:hidden px-2.5 py-1.5 text-xs rounded-md bg-[var(--card)] border border-[var(--border)]">Filters</button>
        <button id="resetBtn" class="px-2.5 py-1.5 text-xs rounded-md bg-[var(--card)] border border-[var(--border)] text-[var(--muted-foreground)] hover:text-[var(--foreground)]">Reset</button>
      </div>
    </header>

    <!-- KPI Strip -->
    <section id="kpiStrip" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-2.5"></section>

    <!-- Filter Bar -->
    <section id="filterPanel" class="hidden sm:block bg-[var(--card)] border border-[var(--border)] rounded-lg p-3">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-2.5 text-xs">
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Status</span>
          <select id="statusFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="all">All Channels</option>
            <option value="booming">Booming Only</option>
            <option value="growing">Growing</option>
            <option value="dormant">Dormant</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Art Style</span>
          <select id="styleFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]"></select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Content Type</span>
          <select id="contentFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]"></select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Language Tier</span>
          <select id="langFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="all">All Languages</option>
            <option value="tier1_en">Tier-1 (High RPM)</option>
            <option value="tier2_global">Tier-2 Global</option>
            <option value="tier3_regional">Tier-3 Regional</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Sort By</span>
          <select id="sortFilter" class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)]">
            <option value="booming">Booming Score (Best to Clone)</option>
            <option value="monthly">Est. Monthly Revenue</option>
            <option value="recent">Recent 15-Vid Revenue</option>
            <option value="apv">Avg Revenue / Video</option>
            <option value="hitRate">500K+ Hit Rate %</option>
            <option value="avgViews">Avg Views / Video</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 min-w-0">
          <span class="text-[var(--muted-foreground)]">Search</span>
          <input id="searchInput" type="text" placeholder="Channel, style, format, tool..." class="w-full rounded-md px-2.5 py-1.5 bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)] placeholder:text-[var(--placeholder)]" />
        </label>
      </div>
    </section>

    <!-- Two Decision Charts: Best Art Style & Best Content Type -->
    <section class="grid grid-cols-1 lg:grid-cols-2 gap-3">
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg p-3.5 min-w-0">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <h2 class="text-sm font-semibold">Revenue by Art Style</h2>
            <p class="text-xs text-[var(--muted-foreground)]">Click any style to filter channels</p>
          </div>
          <div class="flex items-center gap-1 text-xs" id="styleMetricTabs">
            <button data-m="avgMo" class="sm-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--primary)] text-[var(--primary-foreground)]">Avg $/Mo</button>
            <button data-m="sumMo" class="sm-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Total $/Mo</button>
            <button data-m="hitRate" class="sm-tab px-2 py-1 rounded border border-[var(--border)] bg-[var(--background)] text-[var(--muted-foreground)]">Hit Rate %</button>
          </div>
        </div>
        <div id="styleChart" class="space-y-2"></div>
      </div>

      <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg p-3.5 min-w-0">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <h2 class="text-sm font-semibold">Revenue by Content Type / Format</h2>
            <p class="text-xs text-[var(--muted-foreground)]">Click any format to filter channels</p>
          </div>
          <span class="text-xs text-[var(--muted-foreground)] font-mono">Avg Monthly Rev / Channel</span>
        </div>
        <div id="contentChart" class="space-y-2"></div>
      </div>
    </section>

    <!-- Replication Playbook Drawer (opens on channel click) -->
    <section id="playbook" class="hidden bg-[var(--card)] border-2 border-[var(--primary)] rounded-lg p-4 space-y-3"></section>

    <!-- Main Booming Channels Table -->
    <section class="bg-[var(--card)] border border-[var(--border)] rounded-lg overflow-hidden">
      <div class="flex items-center justify-between px-3.5 py-2.5 border-b border-[var(--border)]">
        <h2 class="text-sm font-semibold">AI Channels to Replicate (<span id="tableCount">0</span>)</h2>
        <span class="text-xs text-[var(--muted-foreground)]">Click any channel to open its full Replication Playbook, Prompt Skeleton &amp; Top 5 Videos</span>
      </div>
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-xs">
          <thead>
            <tr class="border-b border-[var(--border)] text-[var(--muted-foreground)] bg-[var(--background)]">
              <th class="py-2 px-3 font-medium">Channel</th>
              <th class="py-2 px-2 font-medium">Status</th>
              <th class="py-2 px-2 font-medium text-right">Est. Monthly</th>
              <th class="py-2 px-2 font-medium text-right">15-Vid Rev</th>
              <th class="py-2 px-2 font-medium text-right">500K+ Hits</th>
              <th class="py-2 px-2 font-medium">Art Style</th>
              <th class="py-2 px-2 font-medium">Content Type &amp; Runtime</th>
              <th class="py-2 px-2.5 font-medium min-w-[260px]">How to Replicate</th>
            </tr>
          </thead>
          <tbody id="channelTbody" class="divide-y divide-[var(--border)]"></tbody>
        </table>
      </div>
    </section>
  </div>

  <script>
    const CHANNELS = {channels_json};
    const CHART_COLORS = ['var(--chart-1)','var(--chart-2)','var(--chart-3)','var(--chart-4)','var(--chart-5)','var(--chart-6)'];
    const STYLE_LIST = [...new Map(CHANNELS.map(c => [c.st, c.stl])).entries()];
    const STYLE_COLOR = Object.fromEntries(STYLE_LIST.map(([slug], i) => [slug, CHART_COLORS[i % CHART_COLORS.length]]));
    const CONTENT_LIST = [...new Set(CHANNELS.map(c => c.ct))];

    const state = {{ status: 'all', style: 'all', content: 'all', lang: 'all', sort: 'booming', q: '', styleMetric: 'avgMo', selectedId: CHANNELS[0]?.id || null }};

    const fmtNum = n => n == null ? '—' : (n >= 1e6 ? (n/1e6).toFixed(2)+'M' : n >= 1e3 ? (n/1e3).toFixed(1)+'K' : String(n));
    const fmtUsd = n => n == null ? '—' : '$' + Math.round(n).toLocaleString('en-US');
    const fmtDur = s => s > 0 ? (s >= 3600 ? `${{Math.floor(s/3600)}}h${{Math.floor((s%3600)/60)}}m` : `${{Math.floor(s/60)}}m${{String(s%60).padStart(2,'0')}}s`) : '—';
    const esc = s => String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

    const styleSel = document.getElementById('styleFilter');
    styleSel.innerHTML = `<option value="all">All Art Styles (${{CHANNELS.length}})</option>` +
      STYLE_LIST.map(([slug, label]) => `<option value="${{slug}}">${{esc(label)}} (${{CHANNELS.filter(c=>c.st===slug).length}})</option>`).join('');

    const contentSel = document.getElementById('contentFilter');
    contentSel.innerHTML = `<option value="all">All Content Types</option>` +
      CONTENT_LIST.map(ct => `<option value="${{esc(ct)}}">${{esc(ct)}} (${{CHANNELS.filter(c=>c.ct===ct).length}})</option>`).join('');

    function getFiltered() {{
      const q = state.q.trim().toLowerCase();
      let list = CHANNELS.filter(c => {{
        if (state.status !== 'all' && c.bs !== state.status) return false;
        if (state.style !== 'all' && c.st !== state.style) return false;
        if (state.content !== 'all' && c.ct !== state.content) return false;
        if (state.lang !== 'all' && c.lt !== state.lang) return false;
        if (q) {{
          const hay = `${{c.name}} ${{c.stl}} ${{c.ct}} ${{c.rf}} ${{c.tl.join(' ')}} ${{c.top.map(v=>v.t).join(' ')}}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
      const sorters = {{
        booming: (a, b) => (b.sc_b - a.sc_b) || (b.mo - a.mo),
        monthly: (a, b) => b.mo - a.mo,
        recent: (a, b) => b.rm - a.rm,
        apv: (a, b) => b.apv - a.apv,
        hitRate: (a, b) => (b.hr - a.hr) || (b.h500 - a.h500),
        avgViews: (a, b) => b.av - a.av,
      }};
      return list.sort(sorters[state.sort] || sorters.booming);
    }}

    function statusBadge(bs) {{
      if (bs === 'booming') return `<span class="px-2 py-0.5 rounded-full text-xs font-medium bg-[var(--success)]/15 text-[var(--success)] border border-[var(--success)]/30">Booming</span>`;
      if (bs === 'growing') return `<span class="px-2 py-0.5 rounded-full text-xs font-medium bg-[var(--warning)]/15 text-[var(--warning)] border border-[var(--warning)]/30">Growing</span>`;
      return `<span class="px-2 py-0.5 rounded-full text-xs font-medium bg-[var(--background)] text-[var(--muted-foreground)] border border-[var(--border)]">Dormant</span>`;
    }}

    function renderKPIs(rows) {{
      const boomingCnt = rows.filter(r => r.bs === 'booming').length;
      const sumMo = rows.reduce((s, r) => s + r.mo, 0);
      const avgHit = rows.length ? (rows.reduce((s, r) => s + r.hr, 0) / rows.length) : 0;

      // Best style & format by avg monthly rev
      const stMap = new Map();
      const ctMap = new Map();
      for (const r of rows) {{
        const a = stMap.get(r.stl) || {{ sum: 0, n: 0 }}; a.sum += r.mo; a.n++; stMap.set(r.stl, a);
        const b = ctMap.get(r.ct) || {{ sum: 0, n: 0 }}; b.sum += r.mo; b.n++; ctMap.set(r.ct, b);
      }}
      const bestStyle = [...stMap.entries()].sort((a,b) => (b[1].sum/b[1].n) - (a[1].sum/a[1].n))[0];
      const bestCt = [...ctMap.entries()].sort((a,b) => (b[1].sum/b[1].n) - (a[1].sum/a[1].n))[0];

      const cards = [
        {{ k: 'Booming Channels', v: `${{boomingCnt}} / ${{rows.length}}`, sub: 'Active & high monthly revenue' }},
        {{ k: 'Est. Monthly Pool', v: fmtUsd(sumMo) + '/mo', sub: rows.length ? `Avg ${{fmtUsd(sumMo/rows.length)}}/ch` : '—' }},
        {{ k: '#1 Revenue Art Style', v: bestStyle ? bestStyle[0].split(' ')[0] + ' ' + (bestStyle[0].split(' ')[1]||'') : '—', sub: bestStyle ? `Avg ${{fmtUsd(bestStyle[1].sum/bestStyle[1].n)}}/mo` : '—' }},
        {{ k: '#1 Content Format', v: bestCt ? bestCt[0].split('(')[0].trim().slice(0,22) : '—', sub: bestCt ? `Avg ${{fmtUsd(bestCt[1].sum/bestCt[1].n)}}/mo` : '—' }},
        {{ k: 'Avg 500K+ Hit Rate', v: avgHit.toFixed(1) + '%', sub: 'Across recent 15 uploads' }},
      ];
      document.getElementById('kpiStrip').innerHTML = cards.map(c => `
        <div class="bg-[var(--card)] border border-[var(--border)] rounded-lg px-3 py-2.5 min-w-0">
          <div class="text-xs text-[var(--muted-foreground)] truncate">${{c.k}}</div>
          <div class="text-base sm:text-lg font-semibold tabular-nums mt-0.5 truncate">${{c.v}}</div>
          <div class="text-xs text-[var(--muted-foreground)] mt-0.5 truncate">${{c.sub}}</div>
        </div>
      `).join('');
    }}

    function renderCharts(rows) {{
      // 1. Style chart
      const bySt = new Map();
      for (const r of rows) {{
        const g = bySt.get(r.st) || {{ slug: r.st, label: r.stl, n: 0, sumMo: 0, hrSum: 0 }};
        g.n++; g.sumMo += r.mo; g.hrSum += r.hr;
        bySt.set(r.st, g);
      }}
      const stItems = [...bySt.values()].map(g => ({{ ...g, avgMo: g.sumMo / g.n, hitRate: g.hrSum / g.n }}));
      const m = state.styleMetric;
      stItems.sort((a, b) => b[m] - a[m]);
      const maxSt = Math.max(1, ...stItems.map(i => i[m]));

      document.getElementById('styleChart').innerHTML = stItems.length ? stItems.map(g => {{
        const pct = Math.max(3, Math.round((g[m] / maxSt) * 100));
        const val = m === 'hitRate' ? g.hitRate.toFixed(1) + '%' : fmtUsd(g[m]) + '/mo';
        const active = state.style === g.slug;
        return `
          <button data-st="${{g.slug}}" class="st-bar w-full text-left rounded px-1.5 py-1 transition ${{active ? 'ring-1 ring-[var(--primary)] bg-[var(--background)]' : 'hover:bg-[var(--background)]'}}">
            <div class="flex justify-between text-xs mb-1 gap-2">
              <span class="truncate font-medium">${{esc(g.label)}} <span class="text-[var(--muted-foreground)] font-normal">(${{g.n}} ch)</span></span>
              <span class="font-mono tabular-nums shrink-0">${{val}}</span>
            </div>
            <div class="w-full h-2 rounded-full bg-[var(--background)] border border-[var(--border)] overflow-hidden">
              <div class="h-full rounded-full" style="width:${{pct}}%; background:${{STYLE_COLOR[g.slug]}}"></div>
            </div>
          </button>`;
      }}).join('') : `<div class="text-xs text-[var(--muted-foreground)] py-4 text-center">No matching channels.</div>`;

      document.querySelectorAll('.st-bar').forEach(b => b.onclick = () => {{
        state.style = state.style === b.dataset.st ? 'all' : b.dataset.st;
        styleSel.value = state.style;
        render();
      }});

      // 2. Content Type chart
      const byCt = new Map();
      for (const r of rows) {{
        const g = byCt.get(r.ct) || {{ ct: r.ct, n: 0, sumMo: 0 }};
        g.n++; g.sumMo += r.mo;
        byCt.set(r.ct, g);
      }}
      const ctItems = [...byCt.values()].map(g => ({{ ...g, avgMo: g.sumMo / g.n }})).sort((a,b) => b.avgMo - a.avgMo);
      const maxCt = Math.max(1, ...ctItems.map(i => i.avgMo));
      document.getElementById('contentChart').innerHTML = ctItems.length ? ctItems.map((g, idx) => {{
        const pct = Math.max(3, Math.round((g.avgMo / maxCt) * 100));
        const active = state.content === g.ct;
        return `
          <button data-ct="${{esc(g.ct)}}" class="ct-bar w-full text-left rounded px-1.5 py-1 transition ${{active ? 'ring-1 ring-[var(--primary)] bg-[var(--background)]' : 'hover:bg-[var(--background)]'}}">
            <div class="flex justify-between text-xs mb-1 gap-2">
              <span class="truncate font-medium">${{esc(g.ct)}} <span class="text-[var(--muted-foreground)] font-normal">(${{g.n}} ch)</span></span>
              <span class="font-mono tabular-nums shrink-0">${{fmtUsd(g.avgMo)}}/mo</span>
            </div>
            <div class="w-full h-2 rounded-full bg-[var(--background)] border border-[var(--border)] overflow-hidden">
              <div class="h-full rounded-full" style="width:${{pct}}%; background:${{CHART_COLORS[idx % CHART_COLORS.length]}}"></div>
            </div>
          </button>`;
      }}).join('') : `<div class="text-xs text-[var(--muted-foreground)] py-4 text-center">No matching channels.</div>`;

      document.querySelectorAll('.ct-bar').forEach(b => b.onclick = () => {{
        state.content = state.content === b.dataset.ct ? 'all' : b.dataset.ct;
        contentSel.value = state.content;
        render();
      }});
    }}

    function renderPlaybook() {{
      const box = document.getElementById('playbook');
      const c = CHANNELS.find(x => x.id === state.selectedId);
      if (!c) {{ box.classList.add('hidden'); return; }}
      box.classList.remove('hidden');
      box.innerHTML = `
        <div class="flex flex-wrap items-start justify-between gap-2 pb-2 border-b border-[var(--border)]">
          <div class="min-w-0">
            <div class="flex flex-wrap items-center gap-2 text-xs">
              ${{statusBadge(c.bs)}}
              <span class="font-medium">${{esc(c.stl)}} (${{c.sc}}% consistent)</span>
              <span class="text-[var(--muted-foreground)]">· ${{esc(c.ct)}}</span>
              <span class="text-[var(--muted-foreground)]">· ${{c.lang.toUpperCase()}} (${{c.lt}})</span>
            </div>
            <h3 class="text-base font-semibold mt-1">Replication Playbook: ${{esc(c.name)}}</h3>
          </div>
          <div class="flex items-center gap-2 shrink-0">
            <a href="${{esc(c.url)}}" target="_blank" rel="noopener" class="px-2.5 py-1 text-xs rounded bg-[var(--primary)] text-[var(--primary-foreground)] font-medium">Open Channel ↗</a>
            <button id="closePlaybook" class="px-2 py-1 text-xs rounded border border-[var(--border)] text-[var(--muted-foreground)]">Close</button>
          </div>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-5 gap-2 text-xs">
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Est. Monthly Rev</div><div class="font-semibold text-sm tabular-nums mt-0.5">${{fmtUsd(c.mo)}}/mo</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Recent ${{c.n}}-Vid Rev</div><div class="font-semibold text-sm tabular-nums mt-0.5">${{fmtUsd(c.rm)}} <span class="text-xs font-normal text-[var(--muted-foreground)]">(${{fmtUsd(c.rl)}}–${{fmtUsd(c.rh)}})</span></div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">500K+ Hit Rate</div><div class="font-semibold text-sm tabular-nums mt-0.5">${{c.h500}}/${{c.n}} (${{c.hr}}%)</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Target Runtime</div><div class="font-semibold text-sm tabular-nums mt-0.5">${{c.dur}} min median</div></div>
          <div class="p-2 rounded bg-[var(--background)] border border-[var(--border)]"><div class="text-[var(--muted-foreground)]">Subscribers</div><div class="font-semibold text-sm tabular-nums mt-0.5">${{fmtNum(c.subs)}}</div></div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-3 text-xs">
          <div class="space-y-2.5">
            <div class="p-2.5 rounded bg-[var(--background)] border border-[var(--border)]">
              <div class="font-semibold mb-1">1. Content &amp; Monetization Formula</div>
              <p class="leading-relaxed">${{esc(c.rf)}}</p>
            </div>
            <div class="p-2.5 rounded bg-[var(--background)] border border-[var(--border)]">
              <div class="font-semibold mb-1">2. Reverse-Engineering Skill &amp; Prompt Skeleton</div>
              <div class="mb-1.5 text-[var(--muted-foreground)]">Skill: <code class="px-1.5 py-0.5 rounded bg-[var(--card)] border border-[var(--border)] text-[var(--code-foreground)]">${{esc(c.sk)}}</code></div>
              <pre class="whitespace-pre-wrap font-mono text-xs p-2 rounded bg-[var(--card)] border border-[var(--border)] leading-relaxed">${{esc(c.ps)}}</pre>
            </div>
            <div class="p-2.5 rounded bg-[var(--background)] border border-[var(--border)]">
              <div class="font-semibold mb-1">3. Production Toolchain</div>
              <div class="text-[var(--muted-foreground)] mb-1">Detected on channel: <span class="text-[var(--foreground)] font-medium">${{c.tl.length ? esc(c.tl.join(', ')) : 'Unstated (use style stack below)'}}</span></div>
              <ul class="list-disc pl-4 space-y-0.5">${{c.tc.map(t => `<li>${{esc(t)}}</li>`).join('')}}</ul>
            </div>
          </div>

          <div class="p-2.5 rounded bg-[var(--background)] border border-[var(--border)]">
            <div class="font-semibold mb-2">4. Top Performing Videos to Reverse-Engineer</div>
            <div class="divide-y divide-[var(--border)]">
              ${{c.top.map(v => `
                <div class="py-2 flex items-start justify-between gap-2">
                  <div class="min-w-0">
                    <a href="https://www.youtube.com/watch?v=${{v.id}}" target="_blank" rel="noopener" class="font-medium text-[var(--link)] hover:underline line-clamp-2">${{esc(v.t)}}</a>
                    <div class="text-[var(--muted-foreground)] mt-0.5">Runtime: ${{fmtDur(v.d)}}</div>
                  </div>
                  <div class="text-right font-mono tabular-nums shrink-0">
                    <div class="font-semibold">${{fmtUsd(v.usd)}}</div>
                    <div class="text-[var(--muted-foreground)]">${{fmtNum(v.v)}} views</div>
                  </div>
                </div>
              `).join('')}}
            </div>
          </div>
        </div>
      `;
      document.getElementById('closePlaybook').onclick = () => {{ state.selectedId = null; render(); }};
    }}

    function renderTable(rows) {{
      document.getElementById('tableCount').textContent = rows.length;
      document.getElementById('channelTbody').innerHTML = rows.length ? rows.map(c => {{
        const sel = state.selectedId === c.id;
        return `
          <tr data-id="${{esc(c.id)}}" class="ch-row cursor-pointer align-top transition ${{sel ? 'bg-[var(--background)]' : 'hover:bg-[var(--background)]'}}">
            <td class="py-2.5 px-3 max-w-[200px]">
              <div class="font-semibold truncate">${{esc(c.name)}}</div>
              <div class="text-[var(--muted-foreground)] truncate mt-0.5">${{fmtNum(c.subs)}} subs · ${{c.lang.toUpperCase()}}</div>
            </td>
            <td class="py-2.5 px-2 whitespace-nowrap">${{statusBadge(c.bs)}}</td>
            <td class="py-2.5 px-2 text-right font-mono tabular-nums whitespace-nowrap font-semibold">${{fmtUsd(c.mo)}}/mo</td>
            <td class="py-2.5 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div>${{fmtUsd(c.rm)}}</div>
              <div class="text-[var(--muted-foreground)]">${{fmtUsd(c.apv)}}/vid</div>
            </td>
            <td class="py-2.5 px-2 text-right font-mono tabular-nums whitespace-nowrap">
              <div class="font-medium">${{c.h500}}/${{c.n}} (${{c.hr}}%)</div>
              <div class="text-[var(--muted-foreground)]">Avg ${{fmtNum(c.av)}}</div>
            </td>
            <td class="py-2.5 px-2 whitespace-nowrap">
              <span class="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full border border-[var(--border)] bg-[var(--background)]">
                <span class="w-2 h-2 rounded-full" style="background:${{STYLE_COLOR[c.st]}}"></span>
                <span>${{c.st}}</span>
              </span>
              <div class="text-[var(--muted-foreground)] mt-1">${{c.sc}}% consistent</div>
            </td>
            <td class="py-2.5 px-2 max-w-[200px]">
              <div class="font-medium leading-snug">${{esc(c.ct)}}</div>
              <div class="text-[var(--muted-foreground)] mt-0.5">Median: ${{c.dur}} min</div>
            </td>
            <td class="py-2.5 px-2.5 max-w-[320px]">
              <p class="leading-snug text-[var(--foreground)] line-clamp-3">${{esc(c.rf)}}</p>
            </td>
          </tr>
        `;
      }}).join('') : `<tr><td colspan="8" class="py-8 text-center text-[var(--muted-foreground)]">No channels match current filters.</td></tr>`;

      document.querySelectorAll('.ch-row').forEach(tr => {{
        tr.onclick = () => {{
          state.selectedId = (state.selectedId === tr.dataset.id) ? null : tr.dataset.id;
          render();
          if (state.selectedId) document.getElementById('playbook').scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
        }};
      }});
    }}

    function render() {{
      const rows = getFiltered();
      renderKPIs(rows);
      renderCharts(rows);
      renderPlaybook();
      renderTable(rows);
    }}

    document.getElementById('statusFilter').onchange = e => {{ state.status = e.target.value; render(); }};
    styleSel.onchange = e => {{ state.style = e.target.value; render(); }};
    contentSel.onchange = e => {{ state.content = e.target.value; render(); }};
    document.getElementById('langFilter').onchange = e => {{ state.lang = e.target.value; render(); }};
    document.getElementById('sortFilter').onchange = e => {{ state.sort = e.target.value; render(); }};
    document.getElementById('searchInput').oninput = e => {{ state.q = e.target.value; render(); }};
    document.getElementById('toggleFiltersBtn').onclick = () => document.getElementById('filterPanel').classList.toggle('hidden');
    document.getElementById('resetBtn').onclick = () => {{
      Object.assign(state, {{ status: 'all', style: 'all', content: 'all', lang: 'all', sort: 'booming', q: '', selectedId: null }});
      document.getElementById('statusFilter').value = 'all';
      styleSel.value = 'all';
      contentSel.value = 'all';
      document.getElementById('langFilter').value = 'all';
      document.getElementById('sortFilter').value = 'booming';
      document.getElementById('searchInput').value = '';
      render();
    }};
    document.querySelectorAll('.sm-tab').forEach(btn => {{
      btn.onclick = () => {{
        state.styleMetric = btn.dataset.m;
        document.querySelectorAll('.sm-tab').forEach(b => {{
          const active = b.dataset.m === state.styleMetric;
          b.className = `sm-tab px-2 py-1 rounded border border-[var(--border)] ${{active ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)] text-[var(--muted-foreground)]'}}`;
        }});
        render();
      }};
    }});

    render();
  </script>
</body>
</html>
"""


def export_dashboard_html(
    records: list[VideoRecord] | None = None,
    path: Path = Path("output/dashboard.html"),
    channels: list[ChannelProfile] | None = None,
) -> Path:
    """Write the interactive Channel-First Booming Revenue & Replication HTML dashboard."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_dashboard_html(records=records, channels=channels), encoding="utf-8")
    return path
