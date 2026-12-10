/** Where Pyodide is loaded from. jsDelivr mirrors the npm package exactly. */
export const PYODIDE_VERSION = '0.29.5';
export const PYODIDE_BASE: string =
  (import.meta.env.VITE_PYODIDE_BASE as string | undefined) || `https://cdn.jsdelivr.net/npm/pyodide@${PYODIDE_VERSION}/`;
/** Rough download size, used until Content-Length headers arrive. */
export const PYODIDE_EXPECTED_BYTES = 11_200_000;
