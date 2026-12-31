for (const image of document.querySelectorAll(".prose img")) {
  if (image.closest("a, button") || !window.HTMLDialogElement) continue;
  const zoom = document.createElement("button");
  zoom.className = "zoom";
  zoom.setAttribute("aria-label", `Enlarge: ${image.alt}`);
  image.replaceWith(zoom);
  zoom.append(image);
  zoom.onclick = () => {
    const dialog = document.createElement("dialog");
    dialog.setAttribute("aria-label", image.alt);
    const close = document.createElement("button");
    close.textContent = "Close";
    const full = new Image();
    full.src = image.src;
    full.alt = image.alt;
    dialog.append(full, close);
    dialog.onclick = () => dialog.close();
    dialog.onclose = () => dialog.remove();
    document.body.append(dialog);
    dialog.showModal();
  };
}
