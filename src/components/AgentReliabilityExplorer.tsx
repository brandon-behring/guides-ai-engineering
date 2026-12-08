/**
 * AgentReliabilityExplorer — an ICAP demo for the Agent Engineering guide (agent evals).
 *
 * Frozen mini_harness.trials output (dump -> JSON -> island): two seeded scripted agents run
 * ten trials on each task of one suite. The chart shows pass@k (some trial of k succeeds) and
 * pass^k (all k succeed) for k = 1..K; the per-task table shows where each agent's failures
 * fall; the disagreement panel shows runs where the outcome grade (end state) and the
 * trajectory grade (required steps) disagree, in each direction. Predict first, then explore.
 *
 * Encoding: colour follows the agent (a fixed site --series-N token from the data), line style
 * follows the metric (solid pass@k, dashed pass^k); every value is also in the readout table.
 * The Evaluation guide's PassAtKExplorer is left unchanged.
 */
import { useState } from 'preact/hooks';

type CurvePt = { k: number; pass_at_k: number; pass_hat_k: number };
type TaskRow = { task: string; goal: string; expected: string; n: number; c: number };
type Agent = {
  key: string; label: string; description: string; series: number; lesson: string;
  curve: CurvePt[]; per_task: TaskRow[]; disagreements: Record<string, number>;
};
type Example = {
  agent: string; task: string; trial: number; goal: string; tools: string[];
  answer: string; outcome: string; trajectory: string;
};
type Kind = {
  label: string; explanation: string; in_this_suite: string;
  count: Record<string, number>; examples: Example[];
};
type Data = {
  name: string; note: string; predict: string; K: number; n_tasks: number; seed: number;
  seed_spread: { text: string };
  agents: Agent[]; disagreements: Record<string, Kind>;
};

const INK = 'var(--color-text,#1a1a19)';
const MUTED = 'var(--color-text-muted,#666)';
const GRID = 'var(--color-border,#ddd)';
const SURFACE = 'var(--color-bg,#fff)';
const color = (a: Agent) => `var(--series-${a.series})`;
const pct = (v: number) => `${Math.round(v * 1000) / 10}%`;
const DASH = '6 4';

export default function AgentReliabilityExplorer({ data }: { data: Data }) {
  const [revealed, setRevealed] = useState(false);
  const [k, setK] = useState(1);
  const kinds = Object.keys(data.disagreements);
  const [kind, setKind] = useState(kinds[0]);

  const W = 600, H = 250, padL = 42, padR = 182, padT = 14, padB = 30;
  const x = (kk: number) => padL + ((kk - 1) / (data.K - 1)) * (W - padL - padR);
  const y = (v: number) => padT + (1 - v) * (H - padT - padB);
  const line = (a: Agent, key: 'pass_at_k' | 'pass_hat_k') =>
    a.curve.map((p) => `${x(p.k)},${y(p[key])}`).join(' ');
  const at = (a: Agent) => a.curve[k - 1];
  const band = (W - padL - padR) / (data.K - 1);

  // Direct end labels; when two agents' labels would collide, nudge them apart.
  const endLabels = data.agents.flatMap((a) => {
    const last = a.curve[a.curve.length - 1];
    const same = Math.abs(last.pass_at_k - last.pass_hat_k) < 0.005;
    return same
      ? [{ a, v: last.pass_at_k, text: `${a.label}: pass@k = pass^k` }]
      : [{ a, v: last.pass_at_k, text: `${a.label}: pass@k` }, { a, v: last.pass_hat_k, text: `${a.label}: pass^k` }];
  }).sort((p, q) => q.v - p.v);
  const placed: number[] = [];
  endLabels.forEach((l) => {
    let yy = y(l.v) + 4;
    for (const prev of placed) if (Math.abs(prev - yy) < 12) yy = prev + 12;
    placed.push(yy);
    (l as any).yy = yy;
  });

  const btn = (active: boolean): any => ({
    padding: '4px 10px', borderRadius: 6, cursor: 'pointer', fontSize: 13,
    border: '1px solid var(--color-border,#ccc)',
    background: active ? 'var(--color-accent,#6366f1)' : 'transparent',
    color: active ? 'white' : 'inherit',
  });
  const cell = { padding: '2px 10px 2px 0', textAlign: 'right' as const };
  const kd = data.disagreements[kind];

  return (
    <div style={{ border: '1px solid var(--color-border,#ddd)', borderRadius: 10, padding: 16, margin: '1.25rem 0', fontSize: 14 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: 8 }}>
        <strong>{data.name}</strong>
        <span style={{ opacity: 0.65, fontSize: 12 }}>
          {data.n_tasks} tasks · {data.K} trials each · seed {data.seed}
        </span>
      </div>
      <p style={{ margin: '6px 0 0', fontSize: 12.5, opacity: 0.8 }}>{data.note}</p>

      <div style={{ margin: '8px 0' }}>
        {data.agents.map((a) => (
          <p key={a.key} style={{ margin: '3px 0', fontSize: 13 }}>
            <span style={{ display: 'inline-block', width: 14, height: 2, background: color(a), verticalAlign: 'middle', marginRight: 6 }} />
            <strong>{a.label}:</strong> {a.description}
          </p>
        ))}
      </div>

      {!revealed ? (
        <div>
          <p style={{ fontSize: 13, margin: '8px 0' }}><strong>Predict first:</strong> {data.predict}</p>
          <button style={{ ...btn(true), padding: '6px 14px' }} onClick={() => setRevealed(true)}>
            Show the trials
          </button>
        </div>
      ) : (
        <div>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '4px 14px', fontSize: 12, margin: '6px 0' }}>
            {data.agents.map((a) => (
              <span key={a.key} style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                <span style={{ width: 14, height: 2, background: color(a), display: 'inline-block' }} />{a.label}
              </span>
            ))}
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
              <svg width={18} height={4}><line x1={0} x2={18} y1={2} y2={2} stroke={INK} stroke-width={2} /></svg>
              pass@k: some trial of k succeeds
            </span>
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
              <svg width={18} height={4}><line x1={0} x2={18} y1={2} y2={2} stroke={INK} stroke-width={2} stroke-dasharray={DASH} /></svg>
              pass^k: all k succeed
            </span>
          </div>

          <svg viewBox={`0 0 ${W} ${H}`} style={{ width: '100%', maxWidth: W, height: 'auto', display: 'block' }}
            role="img" aria-label={`pass@k and pass^k for k from 1 to ${data.K}, per agent`}>
            {[0, 0.25, 0.5, 0.75, 1].map((v) => (
              <g key={v}>
                <line x1={padL} x2={W - padR} y1={y(v)} y2={y(v)} stroke={GRID} stroke-width={1} />
                <text x={padL - 6} y={y(v) + 3} font-size={10} text-anchor="end" fill={MUTED}>{pct(v)}</text>
              </g>
            ))}
            {/* crosshair at the selected k */}
            <line x1={x(k)} x2={x(k)} y1={padT} y2={y(0)} stroke={MUTED} stroke-width={1} />
            {data.agents.map((a) => (
              <g key={a.key}>
                <polyline points={line(a, 'pass_at_k')} fill="none" stroke={color(a)} stroke-width={2}
                  stroke-linejoin="round" stroke-linecap="round" />
                <polyline points={line(a, 'pass_hat_k')} fill="none" stroke={color(a)} stroke-width={2}
                  stroke-dasharray={DASH} stroke-linejoin="round" />
                {[at(a).pass_at_k, at(a).pass_hat_k].map((v, j) => (
                  <circle key={j} cx={x(k)} cy={y(v)} r={4} fill={color(a)} stroke={SURFACE} stroke-width={2} />
                ))}
              </g>
            ))}
            {endLabels.map((l, i) => (
              <text key={i} x={W - padR + 8} y={(l as any).yy} font-size={11} fill={INK}>{l.text}</text>
            ))}
            {data.agents[0].curve.map((p) => (
              <g key={p.k}>
                <text x={x(p.k)} y={H - padB + 14} font-size={10} text-anchor="middle"
                  fill={p.k === k ? INK : MUTED} font-weight={p.k === k ? 700 : 400}>{p.k}</text>
                {/* hit target: the whole column around each k */}
                <rect x={x(p.k) - band / 2} y={padT} width={band} height={H - padT - padB} fill="transparent"
                  style={{ cursor: 'pointer' }} onMouseEnter={() => setK(p.k)} onClick={() => setK(p.k)} />
              </g>
            ))}
            <text x={W - padR} y={H - 2} font-size={10} text-anchor="end" fill={MUTED}>k (trials)</text>
          </svg>

          <label style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12.5, margin: '4px 0' }}>
            <span>k</span>
            <input type="range" min={1} max={data.K} step={1} value={k}
              onInput={(e) => setK(Number((e.target as HTMLInputElement).value))}
              aria-valuetext={`k = ${k}`} style={{ flex: 1, maxWidth: 420 }} />
            <span style={{ minWidth: 40 }}>k = {k}</span>
          </label>

          <div aria-live="polite" style={{
            margin: '6px 0', padding: '8px 10px', borderRadius: 8,
            border: '1px solid var(--color-border,#e5e5e5)', background: 'var(--color-bg-subtle,#fafafa)',
          }}>
            <table style={{ fontSize: 12.5, borderCollapse: 'collapse' }}>
              <thead>
                <tr>
                  <th style={{ textAlign: 'left', padding: '2px 10px 2px 0' }}>at k = {k}</th>
                  <th style={cell}>pass@{k}</th>
                  <th style={cell}>pass^{k}</th>
                </tr>
              </thead>
              <tbody>
                {data.agents.map((a) => (
                  <tr key={a.key}>
                    <td style={{ padding: '2px 10px 2px 0' }}>
                      <span style={{ display: 'inline-block', width: 12, height: 2, background: color(a), verticalAlign: 'middle', marginRight: 6 }} />
                      {a.label}
                    </td>
                    <td style={{ ...cell, fontWeight: 700 }}>{at(a).pass_at_k.toFixed(3)}</td>
                    <td style={{ ...cell, fontWeight: 700 }}>{at(a).pass_hat_k.toFixed(3)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {data.agents.map((a) => (
            <p key={a.key} style={{ margin: '6px 0', fontSize: 13 }}><strong>{a.label}:</strong> {a.lesson}</p>
          ))}
          <p style={{ margin: '6px 0', fontSize: 12.5, opacity: 0.85 }}>{data.seed_spread.text}</p>

          <details style={{ fontSize: 12.5, margin: '8px 0' }}>
            <summary style={{ cursor: 'pointer' }}>Successes per task (out of {data.K} trials)</summary>
            <table style={{ borderCollapse: 'collapse', marginTop: 6 }}>
              <thead>
                <tr>
                  <th style={{ textAlign: 'left', padding: '2px 10px 2px 0' }}>task</th>
                  <th style={{ textAlign: 'left', padding: '2px 10px 2px 0' }}>right end state</th>
                  {data.agents.map((a) => <th key={a.key} style={cell}>{a.label}</th>)}
                </tr>
              </thead>
              <tbody>
                {data.agents[0].per_task.map((t, i) => (
                  <tr key={t.task} style={{ borderTop: '1px solid var(--color-border,#eee)' }}>
                    <td style={{ padding: '2px 10px 2px 0' }} title={t.goal}>{t.task}: {t.goal}</td>
                    <td style={{ padding: '2px 10px 2px 0' }}>{t.expected}</td>
                    {data.agents.map((a) => {
                      const r = a.per_task[i];
                      return (
                        <td key={a.key} style={{ ...cell, fontWeight: r.c === 0 || r.c === r.n ? 700 : 400 }}>
                          {r.c}/{r.n}
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </details>

          <div style={{ marginTop: 10 }}>
            <strong style={{ fontSize: 13 }}>When the two grades disagree</strong>
            <div role="group" aria-label="disagreement kind" style={{ display: 'flex', gap: 4, margin: '6px 0', flexWrap: 'wrap' }}>
              {kinds.map((kk) => (
                <button key={kk} style={btn(kk === kind)} aria-pressed={kk === kind} onClick={() => setKind(kk)}>
                  {data.disagreements[kk].label}
                </button>
              ))}
            </div>
            <p style={{ margin: '4px 0', fontSize: 13 }}>
              {kd.explanation.charAt(0).toUpperCase() + kd.explanation.slice(1)}. {kd.in_this_suite}
            </p>
            <p style={{ margin: '4px 0', fontSize: 12.5 }}>
              Runs of this kind: {data.agents.map((a) => `${a.label} ${kd.count[a.key] ?? 0}`).join(' · ')}
              {' '}(of {data.n_tasks * data.K} each)
            </p>
            {kd.examples.map((e) => (
              <div key={`${e.agent}-${e.task}-${e.trial}`} style={{
                margin: '6px 0', padding: '6px 10px', borderRadius: 8, fontSize: 12.5,
                border: '1px solid var(--color-border,#e5e5e5)', background: 'var(--color-bg-subtle,#fafafa)',
              }}>
                <div style={{ opacity: 0.7, fontSize: 11.5 }}>{e.agent} agent · {e.task}, trial {e.trial}</div>
                <div>Goal: “{e.goal}”</div>
                <div style={{ fontFamily: 'var(--font-code, monospace)', fontSize: 12, margin: '2px 0' }}>
                  tools called: {e.tools.length ? e.tools.join(' → ') : '(none)'}
                </div>
                <div>Answer: “{e.answer}”</div>
                <div>Outcome grade: <strong>{e.outcome}</strong></div>
                <div>Trajectory grade: <strong>{e.trajectory}</strong></div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
