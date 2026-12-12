// The keyed RecipeAnimation owns the frame, controls and localized before/result layout.
// Keep its live timer and oven readout, including the recipe-specific labels, above the media.
function showLabel(svg, id) {
  if (!['19-6', '19-11', '19-13'].includes(id)) return;
  const label = svg.querySelector('text').parentElement;
  label.style.visibility = 'visible';
  if (id === '19-6') {
    label.parentElement.style.transform = 'translate(224px, -15px) scale(1.07)';
  } else {
    label.previousElementSibling.style.visibility = 'visible';
    label.parentElement.style.transform = 'translate(-19px, -46px) scale(1.24)';
  }
}

function playback(svg, video, id) {
  // Drive the existing timer hand with decoded frames. Don't let the SVG loop fade a
  // late or buffering clip, or let a seek show the old frame while the next decodes.
  // The keyed Svelte effect creates the clock after binding the surface.
  const setup = requestAnimationFrame(() => {
    const clock = svg.parentElement.getAnimations().find(a => a.effect.getTiming().duration === 6100);
    clock.pause();
    clock.currentTime = 0;
    if (id === '19-6') {
      function sync(_, frame) {
        if (!video.isConnected) return;
        clock.currentTime = 1000 * frame.mediaTime;
        video.requestVideoFrameCallback(sync);
      }
      video.requestVideoFrameCallback(sync);
    }
  });
  video.muted = video.playsInline = video.autoplay = true;
  let fade;
  video.onended = () => {
    fade = svg.animate({ opacity: [1, 0] }, { delay: 1000, duration: 450, fill: 'forwards' });
    fade.onfinish = () => {
      video.onseeked = () => {
        video.onseeked = null;
        fade.cancel();
        fade = svg.animate({ opacity: [0, 1] }, 450);
        fade.onfinish = () => video.play();
      };
      video.currentTime = 0;
    };
  };
  return () => {
    cancelAnimationFrame(setup);
    video.onended = video.onseeked = null;
    fade?.cancel();
    video.pause();
    video.removeAttribute('src');
    video.load();
  };
}

function mount(svg, id, path, still) {
  const layer = document.createElementNS(svg.namespaceURI, 'foreignObject');
  layer.setAttribute('width', '320');
  layer.setAttribute('height', '200');
  layer.style.visibility = 'visible';
  const media = document.createElement(still ? 'img' : 'video');
  media.style.cssText = 'display:block;width:100%;height:100%';
  media.onerror = () => { layer.textContent = `Cannot load ${path}`; };
  // Chromium can drop the whole composited fade if the SVG root is hidden.
  const drawings = Array.from(svg.children);
  for (const drawing of drawings) drawing.style.visibility = 'hidden';
  showLabel(svg, id);
  svg.prepend(layer);
  layer.append(media);
  const stop = still ? null : playback(svg, media, id);
  media.src = path;
  return () => {
    stop?.();
    layer.remove();
    for (const drawing of drawings) drawing.style.removeProperty('visibility');
  };
}

export function install(views) {
  const params = new URLSearchParams(location.search);
  const codec = params.get('blender');
  let deepLink = Number(params.get('step'));
  let current = [];
  let dispose = [];
  const observe = new MutationObserver(() => {
    if (deepLink) {
      const button = document.querySelectorAll('ol li button')[deepLink - 1];
      if (!button) return;
      deepLink = 0;
      button.click();
      if (!button.hasAttribute('aria-current')) return;
    }
    if (codec !== 'mp4' && codec !== 'webm') return observe.disconnect();
    const drawings = Array.from(document.querySelectorAll('figure svg[viewBox="0 0 320 200"]'));
    if (drawings.length === current.length && drawings.every((node, i) => node === current[i])) return;
    // Svelte replaces the drawing on selection and adds a second SVG on motion changes.
    // Dispose in this microtask, before the next paint, even during a rapid switch.
    dispose.forEach(remove => remove());
    dispose = [];
    current = drawings;
    const step = document.querySelector('ol button[aria-current="step"] span')?.textContent;
    const id = `${location.pathname.split('/').pop()}-${step}`;
    if (!views.includes(id)) return;
    const view = params.get('view') === 'high' && views.includes(`${id}-high`) ? `${id}-high` : id;
    const still = drawings.length === 2;
    dispose = drawings.map((svg, i) => {
      const file = still ? ['0001.png', '0105.png'][i] : `clip.${codec}`;
      return mount(svg, id, `/__blender/${view}/${file}`, still);
    });
  });
  observe.observe(document.body, { childList: true, subtree: true, attributeFilter: ['aria-current'] });
}
