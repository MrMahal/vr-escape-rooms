// npm test : every check, two at a time. `npm test -- quick` skips the long playthroughs.
import { spawn } from 'node:child_process'; const quick = process.argv.includes('quick');
const G = (a, d, e, o) => ['geometry.mjs', a, d, e, o, 'x,-17.1,2.75,0,1.7,1.7'];
const jobs = [
  G('mansion_study', '-3,3,-2.5,2.5,3.3', '0,0;-1.9,-1;1.4,1.2;-1.8,1.2;-1,-1.6', 'mansion_workshop,mansion_tower'), G('mansion_workshop', '-8.8,-3.3,-2.5,2.5,3.5', '-4.3,0;-7.3,-1;-7.3,1.2;-5,-1.2', 'mansion_study,mansion_tower'), G('mansion_tower', '-17,-9.1,-3,3,6.8', '-9.9,1;-14,.5;-14.5,-1.8;-11,2', 'mansion_study,mansion_workshop'),
  ['logic.mjs'], ['comfort.mjs'], ['budget.mjs'],
  ...(quick ? [] : [['play.mjs', 'easy', '3', 'study'], ['play.mjs', 'medium', '4', 'workshop'], ['play.mjs', 'hard', '5', 'tower'], ['VR', 'play.mjs', 'medium', '6', 'study'], ['VR', 'play.mjs', 'hard', '7', 'workshop'], ['VR', 'play.mjs', 'easy', '8', 'tower']]),
];
const t0 = Date.now(), res = []; const one = async () => { for (let j; (j = jobs.shift());) { const vr = j[0] === 'VR', a = vr ? j.slice(1) : j; const t = Date.now(); const r = await new Promise(ok => { const p = spawn('node', ['test/' + a[0], ...a.slice(1)], { env: { ...process.env, ...(vr ? { VR: '1' } : {}) } }); let out = ''; p.stdout.on('data', d => out += d); p.stderr.on('data', d => out += d); const kill = setTimeout(() => p.kill(), 240000); p.on('close', c => { clearTimeout(kill); ok({ c, out }); }); }); const name = (vr ? 'headset ' : '') + a.slice(0, a[0] === 'geometry.mjs' ? 2 : 9).join(' '); res.push(r.c); console.log(`${r.c === 0 ? 'PASS' : 'FAIL'}  ${name}  ${Math.round((Date.now() - t) / 1000)}s`); if (r.c !== 0) console.log(r.out.split('\n').filter(l => !/^ok|solved/.test(l)).map(l => '      ' + l).join('\n')); } };
await Promise.all([one(), one()]); const bad = res.filter(Boolean).length; console.log(`${bad ? bad + ' FAILED' : 'ALL PASSED'} in ${Math.round((Date.now() - t0) / 1000)}s`); process.exit(bad ? 1 : 0);
