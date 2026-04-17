export default function PredictionSidebar({ predictions, topAction, icons }) {
  const sorted = Object.entries(predictions).sort((a, b) => b[1] - a[1]);

  if (sorted.length === 0) {
    return <p style={{ color: '#555', fontStyle: 'italic', fontSize: '0.85rem' }}>Click an action to see predictions</p>;
  }

  return (
    <div className="prediction-list">
      {sorted.map(([action, prob]) => (
        <div key={action} className={`pred-row ${action === topAction ? 'is-top' : ''}`}>
          <span className="pred-icon">{icons[action] || '⚡'}</span>
          <span className="pred-label">{action.replace(/_/g, ' ')}</span>
          <div className="pred-bar-bg">
            <div className="pred-bar-fill" style={{ width: `${Math.round(prob * 100)}%` }}>
              {(prob * 100).toFixed(1)}%
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}
