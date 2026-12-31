import { runDemo } from "./demo.js";

const canvas = document.getElementById("waypoints");
const ctx = canvas.getContext("2d");
const reset = document.getElementById("reset-waypoints");
const step = 40;
const points = [];
let obstacles, index, angle, hits;

function generate() {
  obstacles = [];
  for (let i = 0; i < 10; i++) {
    const x = Math.random() * 800;
    const y = Math.random() * 800;
    const triangle = new Path2D();
    for (let j = 0; j < 3; j++) {
      triangle.lineTo(x + Math.random() * 400 - 200, y + Math.random() * 400 - 200);
    }
    triangle.closePath();
    obstacles.push(triangle);
  }
  for (const x of [50, 650]) {
    for (const y of [50, 450]) {
      const wall = new Path2D();
      wall.rect(x, y, 100, 300);
      obstacles.push(wall);
    }
  }
  points.length = 0;
  index = angle = hits = 0;
  const grid = new Map();
  for (let x = 0; x <= 800; x += step) {
    for (let y = 0; y <= 800; y += step) {
      if (blocked(x, y)) continue;
      const point = { x, y, color: "gray", links: [] };
      for (const neighbor of [grid.get(`${x - step},${y}`), grid.get(`${x},${y - step}`)]) {
        if (neighbor) point.links.push(neighbor);
      }
      grid.set(`${x},${y}`, point);
      points.push(point);
    }
  }
}

function blocked(x, y) {
  return obstacles.some((path) => ctx.isPointInPath(path, x, y));
}

function dot(point, radius) {
  ctx.fillStyle = point.color;
  ctx.beginPath();
  ctx.arc(point.x, point.y, radius, 0, Math.PI * 2);
  ctx.fill();
}

function tick() {
  const active = points[index];
  if (!active) return;
  const radians = angle * Math.PI / 180;
  const dx = Math.cos(radians);
  const dy = Math.sin(radians);
  let hit = false;
  // Match the applet's six samples along each 200-pixel ray.
  for (let distance = 0; distance <= 200; distance += step) {
    if (blocked(active.x + dx * distance, active.y + dy * distance)) {
      hit = true;
      break;
    }
  }
  if (hit) hits++;
  angle += 10;
  if (angle === 360) {
    active.color = `rgb(0, ${Math.floor(255 * Math.min(1, hits / 36 * 1.2))}, 0)`;
    index++;
    angle = hits = 0;
  }

  ctx.clearRect(0, 0, 800, 800);
  ctx.strokeStyle = "gray";
  ctx.beginPath();
  for (const point of points) {
    for (const neighbor of point.links) {
      ctx.moveTo(point.x, point.y);
      ctx.lineTo(neighbor.x, neighbor.y);
    }
  }
  ctx.stroke();
  for (const point of points) dot(point, 10);
  ctx.fillStyle = "black";
  for (const obstacle of obstacles) ctx.fill(obstacle);
  dot(active, 20);
  ctx.beginPath();
  ctx.moveTo(active.x, active.y);
  ctx.lineTo(active.x + dx * 200, active.y + dy * 200);
  ctx.lineWidth = 3;
  ctx.strokeStyle = hit ? "red" : "blue";
  ctx.stroke();
  ctx.lineWidth = 1;
}

reset.hidden = false;
reset.onclick = () => {
  generate();
  tick();
};
generate();
runDemo(canvas, tick, 10);
