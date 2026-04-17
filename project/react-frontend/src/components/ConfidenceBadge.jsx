export default function ConfidenceBadge({ confidence, mode, seqLen }) {
  const colors = { high: '#27ae60', medium: '#f39c12', low: '#e74c3c', none: '#555' };
  const bg = colors[confidence.level] || '#555';
  return (
    <div className="confidence-badge" style={{ borderLeft: `4px solid ${bg}` }}>
      <span className="conf-dot" style={{ background: bg }} />
      <span className="conf-msg">{confidence.message}</span>
      <span className="conf-meta">
        Mode: {mode} | Sequence length: {seqLen} | Certainty: {(confidence.score * 100).toFixed(0)}%
      </span>
    </div>
  );
}
