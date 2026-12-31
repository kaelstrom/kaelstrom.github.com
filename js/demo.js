// Keep the original simulation tick rate, but stop when the demo leaves the viewport.
export function runDemo(canvas, tick, delay) {
  const button = document.getElementById(`toggle-${canvas.id}`);
  let paused = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let visible = false;
  let timer;

  function sync() {
    clearInterval(timer);
    if (visible && !paused) timer = setInterval(tick, delay);
    button.textContent = paused ? "Play" : "Pause";
  }

  button.hidden = false;
  button.onclick = () => {
    paused = !paused;
    sync();
  };
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    sync();
  }).observe(canvas);
  tick();
}
