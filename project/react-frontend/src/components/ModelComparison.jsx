export default function ModelComparison({ data, icons }) {
  const actions = Object.keys(data.hybrid?.predictions || {}).sort(
    (a, b) => (data.hybrid.predictions[b] || 0) - (data.hybrid.predictions[a] || 0)
  );
  return (
    <div className="model-comparison">
      <h3>📊 Model Comparison</h3>
      <table>
        <thead>
          <tr>
            <th>Action</th>
            <th>Markov</th>
            <th>Deep (LSTM)</th>
            <th>Hybrid</th>
          </tr>
        </thead>
        <tbody>
          {actions.map((a) => {
            const m = data.markov?.predictions[a] || 0;
            const d = data.deep?.predictions[a] || 0;
            const h = data.hybrid?.predictions[a] || 0;
            const best = Math.max(m, d, h);
            return (
              <tr key={a}>
                <td>{icons[a] || '⚡'} {a.replace(/_/g, ' ')}</td>
                <td className={m === best && best > 0 ? 'best' : ''}>{(m * 100).toFixed(1)}%</td>
                <td className={d === best && best > 0 ? 'best' : ''}>{(d * 100).toFixed(1)}%</td>
                <td className={h === best && best > 0 ? 'best' : ''}>{(h * 100).toFixed(1)}%</td>
              </tr>
            );
          })}
        </tbody>
        <tfoot>
          <tr>
            <td><strong>Confidence</strong></td>
            <td>{data.markov?.confidence.level}</td>
            <td>{data.deep?.confidence.level}</td>
            <td>{data.hybrid?.confidence.level}</td>
          </tr>
        </tfoot>
      </table>
    </div>
  );
}
