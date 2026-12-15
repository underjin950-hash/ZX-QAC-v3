'use strict';
const field = id => document.getElementById(id);
const tips = [
  'Use the same scans and compare faint strokes, clipping and shaded areas.',
  'Keep the same recognizer and transcript. Count edits before and after preprocessing.',
  'Use the same labeled parts. Count missed defects and false alarms separately.'
];
function refresh(){
  field('hint').textContent=tips[field('use').selectedIndex];
  field('noteText').textContent=[
    'ZX-QAC 4.1.3 / Evaluation',
    field('use').value+' · '+field('platform').value,
    field('stage').value,
    '', 'Success criterion',field('goal').value.trim() || 'Pending',
    '', 'Observations',field('obs').value.trim() || 'No result recorded',
    '', 'No permission to publish or identify the evaluator is granted by this note.'
  ].join('\n');
}
document.querySelectorAll('textarea,select').forEach(el=>el.addEventListener('input',refresh));
field('export').addEventListener('click',()=>{
  refresh();
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([field('noteText').textContent],{type:'text/plain;charset=utf-8'}));
  link.download='ZX-QAC-evaluation.txt';
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),1500);
});
refresh();
