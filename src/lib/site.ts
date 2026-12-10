/**
 * Public links for the site. Change them here (or set VITE_REPO_URL at build
 * time) to point the feedback links somewhere else.
 */
export const REPO_URL: string = import.meta.env.VITE_REPO_URL ?? 'https://github.com/ashoknaik112233/DSA_Animation_problem_solving';

/** Where learners report a mistake or suggest a problem. */
export const FEEDBACK_URL = `${REPO_URL}/issues/new`;

/** A feedback link with the title already filled in for one problem. */
export function reportProblemUrl(id: number, title: string, slug: string) {
  const params = new URLSearchParams({
    title: `[${id}. ${title}] `,
    body: `Problem: ${title} (/problem/${slug})\n\nWhat is wrong or unclear?\n\n`,
  });
  return `${FEEDBACK_URL}?${params.toString()}`;
}
