import { runDemo } from "./demo.js";

const canvas = document.getElementById("mappings");
const ctx = canvas.getContext("2d");
const names = ["position", "velocity", "acceleration", "jerk"];
const colors = ["#0040f0", "#f040f0", "#00ff30", "#f04000"];
const limits = [90, 10, 10, 10];
const motion = names.map(() => [[50, 50], [0, 0], [0, 0], [0, 0]]);
const keys = new Set();
let random = true;

canvas.addEventListener("keydown", (event) => {
  const key = event.key.toLowerCase();
  if (key === "i" && !event.repeat) random = !random;
  keys.add(key);
});
canvas.addEventListener("keyup", (event) => keys.delete(event.key.toLowerCase()));
canvas.addEventListener("blur", () => keys.clear());

function tick() {
  const input = random
    ? [Math.random() - .5, Math.random() - .5]
    : [keys.has("d") - keys.has("a"), keys.has("s") - keys.has("w")];
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "black";
  ctx.fillText(random ? "Random input" : "Keyboard input (WASD)", 210, 18);
  motion.forEach((state, i) => {
    for (const axis of [0, 1]) {
      state[i][axis] = input[axis] * (4 - i) ** 2 * (random ? .6 : .2);
      // Integrate jerk into acceleration, then velocity and position.
      for (let d = 3; d > 0; d--) {
        if (d === 1) state[d][axis] *= .9;
        const value = state[d - 1][axis] + state[d][axis];
        state[d - 1][axis] = Math.max(-limits[d - 1], Math.min(limits[d - 1], value));
      }
      if (Math.abs(state[0][axis]) === limits[0]) {
        for (let d = 1; d <= 3; d++) state[d][axis] = 0;
      }
    }
    const top = i * 200;
    ctx.fillStyle = "#efefef";
    ctx.fillRect(5, top + 5, 190, 190);
    ctx.fillStyle = colors[i];
    ctx.fillRect(state[0][0] + 95, top + state[0][1] + 95, 10, 10);
    ctx.fillStyle = "black";
    ctx.fillText(`Mapping to ${names[i]}`, 210, top + 50);
    state.forEach(([x, y], d) => {
      const prefix = ["", "v", "a", "j"][d];
      ctx.fillText(`${prefix}x: ${x.toFixed(2)}`, 210, top + 80 + d * 20);
      ctx.fillText(`${prefix}y: ${y.toFixed(2)}`, 300, top + 80 + d * 20);
    });
  });
}

ctx.font = "13px monospace";
runDemo(canvas, tick, 25);
