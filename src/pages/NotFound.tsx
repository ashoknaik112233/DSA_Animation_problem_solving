import { Link } from 'react-router-dom';
import { useDocumentMeta } from '../hooks/useDocumentMeta';

export default function NotFound() {
  useDocumentMeta('Page not found');
  return (
    <div className="mx-auto flex max-w-xl flex-col items-center px-5 py-24 text-center">
      <p className="font-mono text-sm text-muted">404</p>
      <h1 className="mt-2 text-3xl font-bold">This station is not on the map</h1>
      <p className="mt-3 text-muted">The page you are looking for does not exist, or it moved.</p>
      <div className="mt-6 flex gap-3">
        <Link to="/" className="btn-solid">Back to the roadmap</Link>
        <Link to="/problems" className="btn-ghost">All problems</Link>
      </div>
    </div>
  );
}
