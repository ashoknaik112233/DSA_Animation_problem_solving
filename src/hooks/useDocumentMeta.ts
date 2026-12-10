import { useEffect } from 'react';

const SITE = 'Code Flow';
const DEFAULT_DESC =
  'Classic algorithm problems explained in our own words, each with brute, better and optimal solutions animated line by line in your browser.';

function setMeta(attr: 'name' | 'property', key: string, value: string) {
  let el = document.head.querySelector<HTMLMetaElement>(`meta[${attr}="${key}"]`);
  if (!el) {
    el = document.createElement('meta');
    el.setAttribute(attr, key);
    document.head.appendChild(el);
  }
  el.setAttribute('content', value);
}

export function useDocumentMeta(title: string | null, description?: string) {
  useEffect(() => {
    const full = title ? `${title} · ${SITE}` : `${SITE} — watch algorithms think, line by line`;
    const desc = description || DEFAULT_DESC;
    document.title = full;
    setMeta('name', 'description', desc);
    setMeta('property', 'og:title', full);
    setMeta('property', 'og:description', desc);
    setMeta('property', 'og:url', window.location.origin + window.location.pathname);
    let link = document.head.querySelector<HTMLLinkElement>('link[rel="canonical"]');
    if (!link) {
      link = document.createElement('link');
      link.rel = 'canonical';
      document.head.appendChild(link);
    }
    link.href = window.location.origin + window.location.pathname;
  }, [title, description]);
}
