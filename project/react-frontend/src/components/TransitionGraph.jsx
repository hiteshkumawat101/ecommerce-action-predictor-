import { useMemo } from 'react';

const COLORS = {
  node: '#334155',
  nodeCurrent: '#f59e0b',
  nodeHighProb: '#3b82f6',
  edge: '#334155',
  edgeActive: '#60a5fa',
  edgeTop: '#fbbf24',
  text: '#e2e8f0',
};

export default function TransitionGraph({ actions, predictions, currentAction, icons }) {
  const positions = useMemo(() => {
    const cx = 250, cy = 210, rx = 180, ry = 170;
    return actions.map((a, i) => {
      const angle = (2 * Math.PI * i) / actions.length - Math.PI / 2;
      return { action: a, x: cx + rx * Math.cos(angle), y: cy + ry * Math.sin(angle) };
    });
  }, [actions]);

  const posMap = useMemo(
    () => Object.fromEntries(positions.map((p) => [p.action, p])),
    [positions]
  );

  const topAction = useMemo(() => {
    const entries = Object.entries(predictions);
    if (entries.length === 0) return null;
    return entries.reduce((a, b) => (a[1] > b[1] ? a : b))[0];
  }, [predictions]);

  const edges = useMemo(() => {
    if (!currentAction || !posMap[currentAction]) return [];
    const from = posMap[currentAction];
    return Object.entries(predictions)
      .filter(([a]) => posMap[a])
      .map(([a, prob]) => {
        const to = posMap[a];
        return { from, to, action: a, prob };
      });
  }, [currentAction, predictions, posMap]);

  return (
    <div className="graph-canvas">
      <svg viewBox="0 0 500 420" className="graph-svg">
        {/* Edges */}
        {edges.map((e) => {
          const isTop = e.action === topAction;
          const width = 1 + e.prob * 8;
          const color = isTop ? COLORS.edgeTop : COLORS.edgeActive;
          const dx = e.to.x - e.from.x;
          const dy = e.to.y - e.from.y;
          const len = Math.sqrt(dx * dx + dy * dy) || 1;
          const r = 24;
          const toX = e.to.x - (dx / len) * r;
          const toY = e.to.y - (dy / len) * r;
          return (
            <g key={e.action} className="graph-edge">
              <defs>
                <marker id={`arrow-${e.action}`} markerWidth="8" markerHeight="6"
                  refX="8" refY="3" orient="auto">
                  <path d="M0,0 L8,3 L0,6 Z" fill={color} />
                </marker>
              </defs>
              <line
                x1={e.from.x} y1={e.from.y} x2={toX} y2={toY}
                stroke={color} strokeWidth={width} opacity={0.4 + e.prob * 0.6}
                markerEnd={`url(#arrow-${e.action})`}
              />
              {e.prob > 0.05 && (
                <text x={(e.from.x + toX) / 2} y={(e.from.y + toY) / 2 - 6}
                  fill={color} fontSize="9" textAnchor="middle" fontWeight="600">
                  {(e.prob * 100).toFixed(0)}%
                </text>
              )}
            </g>
          );
        })}

        {/* Nodes */}
        {positions.map((p) => {
          const prob = predictions[p.action] || 0;
          const isCurrent = p.action === currentAction;
          const isTop = p.action === topAction;
          let fill = COLORS.node;
          let r = 22;
          let stroke = 'transparent';
          if (isCurrent) { fill = COLORS.nodeCurrent; r = 28; stroke = '#fbbf24'; }
          else if (isTop) { fill = '#1e40af'; r = 26; stroke = '#60a5fa'; }
          else if (prob > 0) { fill = `rgba(59,130,246,${0.3 + prob * 0.7})`; r = 22 + prob * 6; }
          return (
            <g key={p.action} className="graph-node" transform={`translate(${p.x},${p.y})`}>
              <circle r={r} fill={fill} stroke={stroke} strokeWidth={isCurrent || isTop ? 3 : 0} />
              <text y={-r - 6} fill={COLORS.text} fontSize="10" textAnchor="middle">
                {icons[p.action] || '⚡'} {p.action.replace(/_/g, ' ')}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
}
