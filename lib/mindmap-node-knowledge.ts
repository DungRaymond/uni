import chemistry from './mindmap-node-knowledge-hoa-duoc';
import physics from './mindmap-node-knowledge-ly-duoc';
import medicine from './mindmap-node-knowledge-y-duoc';

export const mindmapNodeKnowledge: Record<string, Record<string, string>> = {
  'hoa-duoc': chemistry,
  'ly-duoc': physics,
  'y-duoc': medicine,
};
