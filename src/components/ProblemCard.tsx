import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { isSolved, type ProblemProgress } from '../lib/progress';
import type { ProblemSummary } from '../lib/types';
import { DifficultyDot } from './Difficulty';
import { CheckIcon } from './Icons';
import { LevelBadges } from './LevelBadges';

export function ProblemCard({
  problem,
  progress,
  index = 0,
  topic,
}: {
  problem: ProblemSummary;
  progress?: ProblemProgress;
  index?: number;
  /** The roadmap station the learner is browsing; the problem page keeps them in it. */
  topic?: string;
}) {
  const solved = isSolved(progress);
  return (
    <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: Math.min(index, 12) * 0.03 }}>
      <Link
        to={topic ? `/problem/${problem.slug}?topic=${topic}` : `/problem/${problem.slug}`}
        className={`card group flex h-full flex-col gap-3 p-5 transition-all hover:-translate-y-0.5 hover:shadow-lift ${problem.hasContent ? '' : 'opacity-60'}`}
      >
        <div className="flex items-center justify-between gap-2">
          <span className="font-mono text-xs text-muted">#{problem.id}</span>
          <div className="flex items-center gap-2">
            {solved && (
              <span className="inline-flex items-center gap-1 rounded-full bg-solved/15 px-2 py-0.5 text-xs font-medium text-solved">
                <CheckIcon size={12} /> Solved
              </span>
            )}
            <DifficultyDot difficulty={problem.difficulty} showLabel />
          </div>
        </div>
        <h3 className="text-base font-semibold leading-snug group-hover:text-brand">{problem.title}</h3>
        <div className="mt-auto flex items-center justify-between gap-2 pt-1">
          {problem.hasContent ? (
            <span className="chip truncate text-muted">{problem.pattern}</span>
          ) : (
            <span className="chip text-muted">{problem.paidOnly ? 'Premium on source site' : 'Coming soon'}</span>
          )}
          {problem.hasContent && <LevelBadges progress={progress} />}
        </div>
      </Link>
    </motion.div>
  );
}
