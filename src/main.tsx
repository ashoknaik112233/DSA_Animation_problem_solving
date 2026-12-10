import React from 'react';
import ReactDOM from 'react-dom/client';
import './styles/index.css';

function App() {
  return <main className="p-10 text-2xl font-semibold">Code Flow</main>;
}

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
