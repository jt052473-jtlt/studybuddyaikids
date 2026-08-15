export function renderParentGate(onSuccess) {
  const a = Math.floor(Math.random() * 8) + 4;
  const b = Math.floor(Math.random() * 8) + 4;
  const qElem = document.getElementById('parent-gate-question');
  if (qElem) qElem.textContent = `What is ${a} + ${b}?`;
  
  const input = document.getElementById('parent-gate-answer');
  const errElem = document.getElementById('parent-gate-error');
  if (input) input.value = '';
  if (errElem) errElem.textContent = '';

  const submitBtn = document.getElementById('btn-parent-gate-submit');
  if (submitBtn) {
    submitBtn.onclick = () => {
      if (input && parseInt(input.value, 10) === a + b) {
        onSuccess();
      } else {
        if (errElem) errElem.textContent = 'Try again.';
      }
    };
  }
}
