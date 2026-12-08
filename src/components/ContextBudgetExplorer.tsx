/**
 * ContextBudgetExplorer — an ICAP demo for the Agent Engineering guide (context engineering,
 * compaction, sub-agents).
 *
 * Frozen mini_harness output (dump -> JSON -> island): for each scenario, the context sent at
 * every turn or call, stacked by what it holds (instructions, tool definitions, conversation,
 * tool calls and results, ...), with an optional overlay line (the cached prefix, or the working
 * sub-agent's own context) and an optional budget line. Predict first, then compare the
 * scenarios. Every value in the chart is also in the readout panel and the comparison table.
 *
 * Keyboard and screen-reader path: the range slider selects a turn or call, and the readout
 * below it (aria-live) announces every value. The bars inside the chart image respond to the
 * mouse only, as in AgentReliabilityExplorer, so they add no tab stops a screen reader cannot
 * reach inside role="img".
 *
 * Colours: each group keeps one site series token (--series-N) in every demo, chosen in the
 * data, so a group never changes colour between scenarios or demos.
 */
import { useState } from 'preact/hooks';

type Group = { key: string; label: string; roles: string[]; series: number };
type Point = {
  x: number; by_role: Record<string, number>; total: number;
  overlay?: number | null; event?: string; who?: string;
};
type Stat = { label: string; value: number; unit: string };
type Fact = { id: string; label: string; where: string; recall_tokens?: number };
type Returned = {
  name: string; tokens_inside: number; tokens_processed: number;
  tokens_returned: number; returned: string;
};
type Scenario = {
  key: string; label: string; status?: string; status_note?: string; order?: string[];
  lesson: string; points: Point[]; stats: Stat[];
  facts?: Fact[]; facts_note?: string; results?: Returned[];
};
type Data = {
  name: string; note: string; predict: string; unit: string; budget: number | null;
  overlay_label: string; roles: Group[]; scenarios: Scenario[];
  fact_places?: Record<string, string>;
};

const fmt = (n: number) => n.toLocaleString('en-US');
const color = (g: Group) => `var(--series-${g.series})`;
const INK = 'var(--color-text,#1a1a19)';
const MUTED = 'var(--color-text-muted,#666)';
const GRID = 'var(--color-border,#ddd)';
const SURFACE = 'var(--color-bg,#fff)';
const LIMIT = 'var(--fig-crimson,#a03838)';
const PLACE_COLOR: Record<string, string> = {
  context: 'var(--fig-green,#4a7e3f)', memory: 'var(--fig-blue,#3b6fa0)',
  refetch: 'var(--fig-gold,#9d7d34)', lost: 'var(--fig-crimson,#a03838)',
};

/** A round step for the y gridlines: 1, 2 or 5 times a power of ten, about four lines. */
function niceStep(max: number): number {
  const raw = max / 4;
  const p = Math.pow(10, Math.floor(Math.log10(raw)));
  return [1, 2, 5, 10].map((m) => m * p).find((s) => s >= raw) ?? 10 * p;
}

function statText(s: Stat): string {
  if (s.unit === '%') return `${s.value}%`;
  return s.unit ? `${fmt(s.value)} ${s.unit}` : fmt(s.value);
}

export default function ContextBudgetExplorer({ data }: { data: Data }) {
  const [si, setSi] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [sel, setSel] = useState(0);

  const sc = data.scenarios[si];
  const pts = sc.points;
  const cur = pts[Math.min(sel, pts.length - 1)];

  // One y scale for every scenario of the demo, so switching tabs never rescales the bars.
  const top = Math.max(
    data.budget ?? 0,
    ...data.scenarios.flatMap((s) => s.points.flatMap((p) => [p.total, p.overlay ?? 0])),
  );
  const step = niceStep(top);
  const maxY = Math.ceil((top * 1.04) / step) * step;
  const W = 600, H = 240, padL = 46, padR = 10, padT = 24, padB = 30;
  // One x scale too: the longest scenario sets the column width, so a run that stops early
  // (an overflow) shows as missing columns rather than wider ones.
  const nX = Math.max(...data.scenarios.map((s) => s.points.length));
  const band = (W - padL - padR) / nX;
  const barW = Math.min(24, band * 0.62);
  const cx = (i: number) => padL + band * (i + 0.5);
  const y = (v: number) => padT + (1 - v / maxY) * (H - padT - padB);
  const ticks: number[] = [];
  for (let v = 0; v <= maxY + 1e-9; v += step) ticks.push(v);

  const overlayRuns: Point[][] = [];
  pts.forEach((p, i) => {
    if (p.overlay == null) return;
    const prev = i > 0 ? pts[i - 1].overlay : null;
    if (prev == null || overlayRuns.length === 0) overlayRuns.push([]);
    overlayRuns[overlayRuns.length - 1].push(p);
  });
  const indexOf = (p: Point) => pts.indexOf(p);

  const btn = (active: boolean): any => ({
    padding: '4px 10px', borderRadius: 6, cursor: 'pointer', fontSize: 13,
    border: '1px solid var(--color-border,#ccc)',
    background: active ? 'var(--color-accent,#6366f1)' : 'transparent',
    color: active ? 'white' : 'inherit',
  });
  const unitLabel = (p: Point) => `${data.unit} ${p.x}${p.who ? ` (${p.who})` : ''}`;
  const ariaFor = (p: Point) =>
    `${unitLabel(p)}: ${fmt(p.total)} tokens` +
    (p.overlay != null ? `, ${data.overlay_label} ${fmt(p.overlay)}` : '') +
    (p.event ? `. ${p.event}` : '');

  return (
    <div style={{ border: '1px solid var(--color-border,#ddd)', borderRadius: 10, padding: 16, margin: '1.25rem 0', fontSize: 14 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: 8 }}>
        <strong>{data.name}</strong>
        <span style={{ opacity: 0.65, fontSize: 12 }}>
          tokens per {data.unit} · {data.scenarios.length} scenarios
          {data.budget != null ? ` · budget ${fmt(data.budget)}` : ''}
        </span>
      </div>
      <p style={{ margin: '6px 0 0', fontSize: 12.5, opacity: 0.8 }}>{data.note}</p>

      {!revealed ? (
        <div style={{ marginTop: 10 }}>
          <p style={{ fontSize: 13, margin: '8px 0' }}><strong>Predict first:</strong> {data.predict}</p>
          <p style={{ fontSize: 12.5, margin: '4px 0 8px', opacity: 0.8 }}>
            Scenarios: {data.scenarios.map((s) => s.label).join(' · ')}
          </p>
          <button style={{ ...btn(true), padding: '6px 14px' }} onClick={() => setRevealed(true)}>
            Show the runs
          </button>
        </div>
      ) : (
        <div>
          <div role="group" aria-label="scenario" style={{ display: 'flex', gap: 4, margin: '10px 0', flexWrap: 'wrap' }}>
            {data.scenarios.map((s, i) => (
              <button key={s.key} style={btn(i === si)} aria-pressed={i === si}
                onClick={() => { setSi(i); setSel(Math.min(sel, s.points.length - 1)); }}>
                {s.label}
              </button>
            ))}
          </div>

          {sc.order && (
            <p style={{ margin: '4px 0', fontSize: 12.5 }}>
              Slot order: <code>{sc.order.join(' → ')}</code>
            </p>
          )}

          {/* legend: rect keys for the stacked groups, a line key for the overlay */}
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '4px 12px', fontSize: 12, margin: '6px 0' }}>
            {data.roles.map((g) => (
              <span key={g.key} style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                <span style={{ width: 10, height: 10, borderRadius: 2, background: color(g), display: 'inline-block' }} />
                {g.label}
              </span>
            ))}
            {pts.some((p) => p.overlay != null) && (
              <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                <span style={{ width: 14, height: 2, background: INK, display: 'inline-block' }} />
                {data.overlay_label}
              </span>
            )}
            {data.budget != null && (
              <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                <span style={{ width: 14, height: 0, borderTop: `1px solid ${LIMIT}`, display: 'inline-block' }} />
                budget
              </span>
            )}
          </div>

          <svg viewBox={`0 0 ${W} ${H}`} style={{ width: '100%', maxWidth: W, height: 'auto', display: 'block' }}
            role="img" aria-label={`${sc.label}: context tokens per ${data.unit}, stacked by content`}>
            {ticks.map((v) => (
              <g key={v}>
                <line x1={padL} x2={W - padR} y1={y(v)} y2={y(v)} stroke={GRID} stroke-width={1} />
                <text x={padL - 6} y={y(v) + 3} font-size={10} text-anchor="end" fill={MUTED}>{fmt(v)}</text>
              </g>
            ))}
            {pts.map((p, i) => {
              let base = 0;
              const segs = data.roles.filter((g) => (p.by_role[g.key] ?? 0) > 0);
              const active = i === sel;
              return (
                <g key={i} onMouseEnter={() => setSel(i)} onClick={() => setSel(i)}
                  style={{ cursor: 'pointer' }}>
                  {/* hit target: the whole band, taller than the bar */}
                  <rect x={cx(i) - band / 2} y={padT} width={band} height={H - padT - padB}
                    fill={active ? 'var(--color-bg-subtle,#f4f4f4)' : 'transparent'} />
                  {segs.map((g, j) => {
                    const v = p.by_role[g.key];
                    const y0 = y(base), y1 = y(base + v);
                    base += v;
                    const isTop = j === segs.length - 1;
                    // 2px surface gap between segments: each segment gives up 1px at each joint
                    const gapBelow = j > 0 ? 1 : 0, gapAbove = isTop ? 0 : 1;
                    const h = Math.max(0, y0 - y1 - gapBelow - gapAbove);
                    return (
                      <rect key={g.key} x={cx(i) - barW / 2} y={y1 + gapAbove} width={barW} height={h}
                        rx={isTop ? Math.min(4, h / 2) : 0} fill={color(g)} />
                    );
                  })}
                  {p.event && (
                    <text x={cx(i)} y={Math.max(padT + 8, y(p.total) - 5)} font-size={11} text-anchor="middle" fill={INK}>▾</text>
                  )}
                  <text x={cx(i)} y={H - padB + 13} font-size={10} text-anchor="middle"
                    fill={active ? INK : MUTED} font-weight={active ? 700 : 400}>{p.x}</text>
                </g>
              );
            })}

            {data.budget != null && (
              <g style={{ pointerEvents: 'none' }}>
                <line x1={padL} x2={W - padR} y1={y(data.budget)} y2={y(data.budget)} stroke={LIMIT} stroke-width={1.5} />
                <text x={padL + 4} y={y(data.budget) - 4} font-size={10} fill={LIMIT}
                  stroke={SURFACE} stroke-width={3} paint-order="stroke">
                  budget {fmt(data.budget)}
                </text>
              </g>
            )}

            {overlayRuns.map((run, r) => (
              <g key={r} style={{ pointerEvents: 'none' }}>
                {run.length > 1 && (
                  <polyline points={run.map((p) => `${cx(indexOf(p))},${y(p.overlay as number)}`).join(' ')}
                    fill="none" stroke={INK} stroke-width={2} stroke-linejoin="round" stroke-linecap="round" />
                )}
                {run.map((p) => (
                  <circle key={p.x} cx={cx(indexOf(p))} cy={y(p.overlay as number)} r={4}
                    fill={INK} stroke={SURFACE} stroke-width={2} />
                ))}
              </g>
            ))}
            <text x={padL - 6} y={10} font-size={10} text-anchor="end" fill={MUTED}>tokens</text>
            <text x={W - padR} y={H - 2} font-size={10} text-anchor="end" fill={MUTED}>{data.unit}</text>
          </svg>

          <label style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12.5, margin: '4px 0' }}>
            <span>{data.unit}</span>
            <input type="range" min={0} max={pts.length - 1} step={1} value={Math.min(sel, pts.length - 1)}
              onInput={(e) => setSel(Number((e.target as HTMLInputElement).value))}
              aria-valuetext={ariaFor(cur)} style={{ flex: 1, maxWidth: 420 }} />
            <span style={{ minWidth: 70 }}>{unitLabel(cur)}</span>
          </label>

          {/* the readout: every group's value at the selected point (also the table view) */}
          <div aria-live="polite" style={{
            margin: '6px 0', padding: '8px 10px', borderRadius: 8,
            border: '1px solid var(--color-border,#e5e5e5)', background: 'var(--color-bg-subtle,#fafafa)',
          }}>
            <div style={{ fontSize: 12.5, marginBottom: 4 }}>
              <strong>{fmt(cur.total)}</strong> tokens sent at {unitLabel(cur)}
              {data.budget != null && cur.total > data.budget && (
                <strong style={{ color: LIMIT }}> · over the {fmt(data.budget)}-token budget</strong>
              )}
              {cur.overlay != null && <span> · {data.overlay_label}: <strong>{fmt(cur.overlay)}</strong></span>}
            </div>
            <table style={{ fontSize: 12.5, borderCollapse: 'collapse' }}>
              <tbody>
                {data.roles.map((g) => (
                  <tr key={g.key}>
                    <td style={{ padding: '1px 8px 1px 0', textAlign: 'right', fontWeight: 600 }}>{fmt(cur.by_role[g.key] ?? 0)}</td>
                    <td style={{ padding: '1px 0' }}>
                      <span style={{ display: 'inline-block', width: 12, height: 2, background: color(g), verticalAlign: 'middle', marginRight: 6 }} />
                      {g.label}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            {cur.event && <div style={{ fontSize: 12.5, marginTop: 4 }}>▾ {cur.event}</div>}
          </div>

          {sc.status && sc.status !== 'complete' && sc.status_note && (
            <p style={{ margin: '6px 0', fontSize: 13, color: LIMIT }}><strong>{sc.status}:</strong> {sc.status_note}</p>
          )}

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, margin: '8px 0' }}>
            {sc.stats.map((s) => (
              <div key={s.label} style={{ padding: '6px 10px', borderRadius: 8, border: '1px solid var(--color-border,#ddd)', minWidth: 110 }}>
                <div style={{ fontSize: 17, fontWeight: 700 }}>{statText(s)}</div>
                <div style={{ fontSize: 11.5, opacity: 0.75 }}>{s.label}</div>
              </div>
            ))}
          </div>

          {sc.facts && (
            <div style={{ margin: '8px 0' }}>
              <div style={{ fontSize: 12.5, fontWeight: 600, marginBottom: 2 }}>Where each planted fact is at the end</div>
              {sc.facts_note && <div style={{ fontSize: 12.5, opacity: 0.8, marginBottom: 4 }}>{sc.facts_note}</div>}
              <table style={{ fontSize: 12.5, borderCollapse: 'collapse' }}>
                <tbody>
                  {sc.facts.map((f) => (
                    <tr key={f.id}>
                      <td style={{ padding: '2px 10px 2px 0' }}>{f.label}</td>
                      <td style={{ padding: '2px 0', color: PLACE_COLOR[f.where] ?? INK, fontWeight: 600 }}>
                        {f.where === 'lost' ? '✗ ' : '✓ '}{data.fact_places?.[f.where] ?? f.where}
                        {f.recall_tokens != null && `, at ${fmt(f.recall_tokens)} tokens`}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {sc.results && (
            <div style={{ margin: '8px 0' }}>
              <div style={{ fontSize: 12.5, fontWeight: 600, marginBottom: 2 }}>What each sub-agent handed back</div>
              {sc.results.map((r) => (
                <div key={r.name} style={{ fontSize: 12.5, margin: '4px 0', padding: '4px 8px', borderRadius: 5, border: '1px dashed var(--color-border,#ddd)' }}>
                  <span style={{ opacity: 0.7 }}>
                    {r.name}: own context {fmt(r.tokens_inside)}, processed {fmt(r.tokens_processed)}, returned {fmt(r.tokens_returned)} tokens
                  </span>
                  <div style={{ fontFamily: 'var(--font-code, monospace)', fontSize: 12 }}>{r.returned}</div>
                </div>
              ))}
            </div>
          )}

          <p style={{ margin: '8px 0', fontSize: 13 }}><strong>Lesson:</strong> {sc.lesson}</p>

          <details style={{ fontSize: 12.5, marginTop: 6 }}>
            <summary style={{ cursor: 'pointer' }}>Compare all scenarios</summary>
            <div style={{ overflowX: 'auto' }}>
              <table style={{ borderCollapse: 'collapse', marginTop: 6 }}>
                <thead>
                  <tr>
                    <th style={{ textAlign: 'left', padding: '2px 10px 2px 0' }}>scenario</th>
                    {data.scenarios[0].stats.map((s) => (
                      <th key={s.label} style={{ textAlign: 'right', padding: '2px 0 2px 10px', fontWeight: 600 }}>{s.label}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {data.scenarios.map((s) => (
                    <tr key={s.key} style={{ borderTop: '1px solid var(--color-border,#eee)' }}>
                      <td style={{ padding: '2px 10px 2px 0' }}>{s.label}</td>
                      {s.stats.map((st) => (
                        <td key={st.label} style={{ textAlign: 'right', padding: '2px 0 2px 10px' }}>{statText(st)}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </details>
        </div>
      )}
    </div>
  );
}
