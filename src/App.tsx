import { lazy, Suspense } from 'react';
import { BrowserRouter, MemoryRouter, Route, Routes } from 'react-router-dom';
import { Layout } from './components/Layout';
import About from './pages/About';
import Home from './pages/Home';
import NotFound from './pages/NotFound';
import Problems from './pages/Problems';
import Topic from './pages/Topic';

// The problem page pulls in the player, visualisers and the Pyodide worker,
// so it is split out and only loaded when a problem is opened.
const Problem = lazy(() => import('./pages/Problem'));

function PageFallback() {
  return (
    <div className="mx-auto max-w-6xl p-8" aria-busy="true">
      <div className="card h-40 animate-pulse" />
    </div>
  );
}

// The preview build runs inside a sandboxed frame without real URLs, so it
// keeps the route in memory instead.
const Router = import.meta.env.VITE_ROUTER === 'memory' ? MemoryRouter : BrowserRouter;

export default function App() {
  return (
    <Router>
      <Routes>
        <Route element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="problems" element={<Problems />} />
          <Route path="topic/:slug" element={<Topic />} />
          <Route
            path="problem/:slug"
            element={
              <Suspense fallback={<PageFallback />}>
                <Problem />
              </Suspense>
            }
          />
          <Route path="about" element={<About />} />
          <Route path="*" element={<NotFound />} />
        </Route>
      </Routes>
    </Router>
  );
}
