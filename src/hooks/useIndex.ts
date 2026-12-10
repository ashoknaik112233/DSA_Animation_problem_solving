import { useEffect, useState } from 'react';
import { loadIndex } from '../lib/data';
import type { ProblemSummary, Topic } from '../lib/types';

interface IndexState {
  problems: ProblemSummary[];
  topics: Topic[];
  loading: boolean;
  error: string | null;
}

let snapshot: IndexState = { problems: [], topics: [], loading: true, error: null };

export function useIndex(): IndexState {
  const [state, setState] = useState<IndexState>(snapshot);
  useEffect(() => {
    let alive = true;
    loadIndex()
      .then(({ problems, topics }) => {
        snapshot = { problems, topics, loading: false, error: null };
        if (alive) setState(snapshot);
      })
      .catch((e: unknown) => {
        if (alive) setState({ ...snapshot, loading: false, error: e instanceof Error ? e.message : String(e) });
      });
    return () => {
      alive = false;
    };
  }, []);
  return state;
}
