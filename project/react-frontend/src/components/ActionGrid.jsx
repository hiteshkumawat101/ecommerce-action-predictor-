import { useState } from 'react';
import { motion } from 'framer-motion';

export default function ActionGrid({ actions, predictions, topAction, icons, onClick, whatifData }) {
  const [hover, setHover] = useState(null);

  return (
    <div className="action-grid">
      {actions.map((action) => {
        const prob = predictions[action] || 0;
        const isTop = action === topAction;
        const hue = isTop ? 48 : 210;
        const glowWidth = `${Math.round(prob * 100)}%`;
        const whatif = whatifData?.[action];
        return (
          <motion.div
            key={action}
            className={`action-card ${isTop ? 'top-predicted' : ''}`}
            onClick={() => onClick(action)}
            onMouseEnter={() => setHover(action)}
            onMouseLeave={() => setHover(null)}
            whileTap={{ scale: 0.95 }}
            animate={{
              boxShadow: prob > 0
                ? `0 0 ${Math.round(prob * 30)}px ${Math.round(prob * 10)}px hsla(${hue}, 80%, 55%, ${prob * 0.6})`
                : '0 0 0px 0px transparent',
            }}
            transition={{ duration: 0.4 }}
          >
            <span className="icon">{icons[action] || '⚡'}</span>
            <span className="label">{action.replace(/_/g, ' ')}</span>
            <div className="glow-bar" style={{ width: glowWidth, background: `hsl(${hue}, 80%, 55%)` }} />
            {hover === action && whatif && (
              <div className="whatif-tooltip">
                If clicked → <strong>{whatif.next_top?.replace(/_/g, ' ')}</strong> ({(whatif.probability * 100).toFixed(0)}%)
              </div>
            )}
          </motion.div>
        );
      })}
    </div>
  );
}
