/**
 * Which roadmap station the learner is working through. A problem can belong
 * to several topics; the one the learner picked on the roadmap is carried in
 * the URL (?topic=…) and remembered here, so the sidebar, breadcrumb and
 * next/previous stay on that station until they pick another one.
 */
import type { Topic } from './types';

const KEY = 'codeflow:topic';

export function rememberTopic(slug: string) {
  try {
    localStorage.setItem(KEY, slug);
  } catch {
    /* ignore */
  }
}

function remembered(): string | null {
  try {
    return localStorage.getItem(KEY);
  } catch {
    return null;
  }
}

/** The station to show for a problem: the URL's, else the remembered one, else the problem's first topic. */
export function pickTopic(problemTopics: Topic[], fromUrl: string | null): Topic | undefined {
  const byUrl = fromUrl ? problemTopics.find((t) => t.slug === fromUrl) : undefined;
  if (byUrl) return byUrl;
  const last = remembered();
  return problemTopics.find((t) => t.slug === last) ?? problemTopics[0];
}

export function problemHref(slug: string, topic?: string) {
  return topic ? `/problem/${slug}?topic=${topic}` : `/problem/${slug}`;
}
