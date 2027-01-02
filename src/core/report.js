/** Keeps a short local log so problems on the headset can be read back later. Nothing is sent anywhere. */
const lines = (() => { try { return JSON.parse(localStorage.getItem('ver.log')) ?? []; } catch { return []; } })();
export function log(m) { lines.push(`${new Date().toISOString().slice(5, 19)} ${m}`); while (lines.length > 160) lines.shift(); try { localStorage.setItem('ver.log', JSON.stringify(lines)); } catch { /* full or private */ } }
export const report = () => [navigator.userAgent, ...lines].join('\n');
addEventListener('error', e => log(`ERROR ${e.message} ${e.filename?.split('/').pop()}:${e.lineno}`)); addEventListener('unhandledrejection', e => log(`REJECT ${e.reason?.message ?? e.reason}`));
