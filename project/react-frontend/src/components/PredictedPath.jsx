import { motion } from 'framer-motion';

export default function PredictedPath({ data, icons }) {
  return (
    <div className="predicted-path">
      <h3>🔮 Predicted Journey</h3>
      <div className="path-steps">
        {data.input_sequence.map((a, i) => (
          <span key={`in-${i}`} className="path-chip past">{icons[a] || '⚡'} {a.replace(/_/g, ' ')}</span>
        ))}
        <span className="path-divider">➤</span>
        {data.predicted_path.map((step, i) => (
          <motion.span key={`pred-${i}`} className={`path-chip future ${step.confidence}`}
            initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.15 }}>
            {icons[step.action] || '⚡'} {step.action.replace(/_/g, ' ')}
            <span className="path-prob">{(step.probability * 100).toFixed(0)}%</span>
          </motion.span>
        ))}
      </div>
    </div>
  );
}
