import { useState, useCallback, useEffect } from 'react';
import axios from 'axios';
import ActionGrid from './components/ActionGrid';
import PredictionSidebar from './components/PredictionSidebar';
import SequenceTimeline from './components/SequenceTimeline';
import TransitionGraph from './components/TransitionGraph';
import ModelComparison from './components/ModelComparison';
import PredictedPath from './components/PredictedPath';
import ConfidenceBadge from './components/ConfidenceBadge';
import './App.css';

const API = 'http://127.0.0.1:8000';

const ACTION_ICONS = {
  login: '🔐', logout: '🚪', search: '🔍', browse_home: '🏠',
  view_product: '👁️', add_to_cart: '🛒', remove_from_cart: '❌',
  checkout: '💳', payment: '💰',
};

export default function App() {
  const [actions, setActions] = useState([]);
  const [sequence, setSequence] = useState([]);
  const [predictions, setPredictions] = useState({});
  const [topAction, setTopAction] = useState(null);
  const [confidence, setConfidence] = useState(null);
  const [mode, setMode] = useState('hybrid');
  const [loading, setLoading] = useState(false);
  const [comparison, setComparison] = useState(null);
  const [predictedPath, setPredictedPath] = useState(null);
  const [whatifData, setWhatifData] = useState(null);
  const [showCompare, setShowCompare] = useState(false);

  useEffect(() => {
    axios.get(`${API}/actions`).then((r) => setActions(r.data.actions));
  }, []);

  const fetchAll = useCallback(async (seq, m) => {
    if (seq.length === 0) {
      setPredictions({}); setTopAction(null); setConfidence(null);
      setComparison(null); setPredictedPath(null); setWhatifData(null);
      return;
    }
    setLoading(true);
    try {
      const [predRes, pathRes, whatifRes] = await Promise.all([
        axios.post(`${API}/predict`, { sequence: seq, mode: m }),
        axios.post(`${API}/predict-path`, { sequence: seq, mode: m, steps: 5 }),
        axios.post(`${API}/whatif`, { sequence: seq, mode: m }),
      ]);
      setPredictions(predRes.data.predictions);
      setTopAction(predRes.data.top_action);
      setConfidence(predRes.data.confidence);
      setPredictedPath(pathRes.data);
      setWhatifData(whatifRes.data.scenarios);
      if (showCompare) {
        const cmpRes = await axios.post(`${API}/compare`, { sequence: seq });
        setComparison(cmpRes.data);
      }
    } catch (e) { console.error(e); }
    finally { setLoading(false); }
  }, [showCompare]);

  const handleClick = useCallback(
    (action) => { const next = [...sequence, action]; setSequence(next); fetchAll(next, mode); },
    [sequence, mode, fetchAll]
  );

  const handleReset = () => {
    setSequence([]); setPredictions({}); setTopAction(null); setConfidence(null);
    setComparison(null); setPredictedPath(null); setWhatifData(null);
  };

  const handleModeChange = (e) => {
    const m = e.target.value; setMode(m);
    if (sequence.length > 0) fetchAll(sequence, m);
  };

  const toggleCompare = async () => {
    const next = !showCompare;
    setShowCompare(next);
    if (next && sequence.length > 0) {
      const cmpRes = await axios.post(`${API}/compare`, { sequence });
      setComparison(cmpRes.data);
    } else { setComparison(null); }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🧠 Next-Action Prediction Engine</h1>
        <p className="subtitle">Click actions to simulate a user journey — the AI predicts your next move</p>
        <div className="controls">
          <select value={mode} onChange={handleModeChange} className="mode-select">
            <option value="markov">Markov</option>
            <option value="deep">Deep Learning</option>
            <option value="hybrid">Hybrid (Dynamic)</option>
          </select>
          <button onClick={toggleCompare} className={`compare-btn ${showCompare ? 'active' : ''}`}>
            {showCompare ? '✕ Hide' : '📊'} Compare Models
          </button>
          <button onClick={handleReset} className="reset-btn">Reset Journey</button>
        </div>
      </header>

      <SequenceTimeline sequence={sequence} icons={ACTION_ICONS} />

      {confidence && <ConfidenceBadge confidence={confidence} mode={mode} seqLen={sequence.length} />}

      {predictedPath && predictedPath.predicted_path.length > 0 && (
        <PredictedPath data={predictedPath} icons={ACTION_ICONS} />
      )}

      {showCompare && comparison && <ModelComparison data={comparison} icons={ACTION_ICONS} />}

      <div className="main-layout">
        <div className="graph-panel">
          <h2>Transition Graph</h2>
          <TransitionGraph actions={actions} predictions={predictions}
            currentAction={sequence[sequence.length - 1] || null} icons={ACTION_ICONS} />
        </div>
        <div className="right-panel">
          <div className="grid-section">
            <h2>Actions {loading && <span className="loading-dot">●</span>}</h2>
            <ActionGrid actions={actions} predictions={predictions} topAction={topAction}
              icons={ACTION_ICONS} onClick={handleClick} whatifData={whatifData} />
          </div>
          <div className="sidebar-section">
            <h2>Predictions</h2>
            <PredictionSidebar predictions={predictions} topAction={topAction} icons={ACTION_ICONS} />
          </div>
        </div>
      </div>
    </div>
  );
}
