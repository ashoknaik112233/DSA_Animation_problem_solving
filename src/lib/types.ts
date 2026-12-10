export type Difficulty = 'Easy' | 'Medium' | 'Hard';
export type LevelKey = 'brute' | 'better' | 'optimal';
export const LEVELS: LevelKey[] = ['brute', 'better', 'optimal'];
export const LEVEL_LABEL: Record<LevelKey, string> = { brute: 'Brute', better: 'Better', optimal: 'Optimal' };
export const LEVEL_SHORT: Record<LevelKey, string> = { brute: 'B', better: 'M', optimal: 'O' };

export interface ProblemSummary {
  id: number;
  title: string;
  slug: string;
  difficulty: Difficulty;
  topics: string[];
  pattern?: string;
  hasContent: boolean;
  hasAnimation: boolean;
  paidOnly?: boolean;
  core?: boolean;
  acRate?: number;
}

export interface Topic {
  slug: string;
  name: string;
  blurb: string;
  order: number;
  count: number;
  contentCount: number;
  coreCount: number;
}

export interface ProblemMeta {
  id: number;
  title: string;
  slug: string;
  difficulty: Difficulty;
  topics: string[];
  pattern: string;
  leetcodeUrl: string;
  hasAnimation: boolean;
  whyFaster?: { better?: string; optimal?: string };
}

export type Notes = Partial<Record<LevelKey, Record<string, string>>>;

export interface ProblemContent {
  meta: ProblemMeta;
  question: string;
  answer: string;
  code: Record<LevelKey, string>;
  notes: Notes;
}
