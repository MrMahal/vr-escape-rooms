export const ROOMS = [
  { id: 'mansion', title: "Clockmaker's Mansion", sub: 'Three rooms, about an hour. Every clock has stopped.', load: () => import('./mansion.js') },
  { id: 'temple', title: 'The Lost Temple', sub: 'A jungle ruin, ten puzzles, and a sun that needs waking.', load: () => import('./temple.js') },
];
