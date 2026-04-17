import { motion, AnimatePresence } from 'framer-motion';

export default function SequenceTimeline({ sequence, icons }) {
  if (sequence.length === 0) {
    return (
      <div className="timeline">
        <span className="timeline-empty">Your journey will appear here — click an action to start</span>
      </div>
    );
  }

  return (
    <div className="timeline">
      <AnimatePresence>
        {sequence.map((action, i) => (
          <motion.div
            key={`${action}-${i}`}
            className="timeline-step"
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.25 }}
          >
            <span>{icons[action] || '⚡'}</span>
            <span>{action.replace(/_/g, ' ')}</span>
          </motion.div>
        ))}
      </AnimatePresence>
      {sequence.length > 0 && <span className="timeline-arrow">→ ?</span>}
    </div>
  );
}
