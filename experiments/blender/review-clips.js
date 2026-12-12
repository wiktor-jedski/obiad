// With the proxy running: bun review-clips.js [280-2 19-6-high ...]
import assert from 'node:assert/strict';
import { launch, steps, svg } from './review.js';
import { cases, origin, out, views } from './preview.js';

const selected = process.argv.length > 2 ? process.argv.slice(2) : views;
for (const id of selected) assert(views.includes(id), `Unknown case ${id}`);

// Observe each painted selection, not just the DOM after playback has settled.
function watchSelection(ids) {
  window.flashes = [];
  function inspect() {
    const step = document.querySelector('ol button[aria-current="step"] span')?.textContent;
    if (step) {
      const id = `${location.pathname.split('/').pop()}-${step}`;
      for (const media of document.querySelectorAll('figure video, figure foreignObject img')) {
        const path = new URL(media.currentSrc || media.src).pathname;
        if (path.split('/')[2].replace(/-high$/, '') !== id) window.flashes.push([id, path]);
      }
      if (ids.includes(id)) {
        for (const node of document.querySelectorAll('figure svg[viewBox="0 0 320 200"]')) {
          if (!node.querySelector(':scope > foreignObject') || Array.from(node.children).some(child =>
            child.localName !== 'foreignObject' && getComputedStyle(child).visibility !== 'hidden')) {
            window.flashes.push([id, 'SVG']);
          }
        }
      }
    }
    requestAnimationFrame(inspect);
  }
  requestAnimationFrame(inspect);
}

async function checkStep(page, step) {
  const list = page.locator(steps);
  const active = page.locator(`${steps}[aria-current="step"]`);
  assert.equal(await active.locator('span').innerText(), String(step));
  const caption = await page.locator('figure figcaption').innerText();
  assert.equal((await active.innerText()).replace(/^\d+\s*/, ''), caption);
  const count = await list.count();
  assert.equal(await page.locator('[role="group"]:has(> figure) > p').innerText(), `${step}/${count}`);
  assert.equal(await page.locator('figure button').count(), 2 - Number(step === 1) - Number(step === count));
}

async function checkNavigation(page) {
  const arrow = text => page.locator('figure button').filter({ hasText: text });
  await arrow('›').click();
  await checkStep(page, 3);
  await page.locator('figure foreignObject').last().waitFor();
  await arrow('‹').click();
  await checkStep(page, 2);
  for (const step of [1, 2, 1, 3, 9, 17, 2]) await page.locator(steps).nth(step - 1).click();
  await checkStep(page, 2);
  await page.waitForFunction(() => document.querySelector('figure video')?.currentTime > 0 ||
    document.querySelector('figure foreignObject img')?.naturalWidth === 640);
}

async function replay(page) {
  // Observe the actual end, hold, hidden rewind and replay, with no synthetic seek or rate change.
  const video = page.locator('figure video');
  const result = await video.evaluate(v => new Promise(resolve => {
    const opacity = () => Number(getComputedStyle(v.closest('svg')).opacity);
    const deadline = setTimeout(() => resolve(null), 9000);
    v.addEventListener('ended', () => {
      const end = performance.now();
      let held;
      setTimeout(() => { held = opacity(); }, 800);
      v.addEventListener('seeking', () => {
        const hidden = opacity();
        const rewind = performance.now() - end;
        v.addEventListener('playing', () => {
          clearTimeout(deadline);
          resolve({ held, hidden, rewind, replay: performance.now() - end, visible: opacity() });
        }, { once: true });
      }, { once: true });
    }, { once: true });
  }));
  assert(result, 'No replay');
  assert.equal(result.held, 1);
  assert.equal(result.hidden, 0);
  assert.equal(result.visible, 1);
  assert(result.rewind >= 1400 && result.rewind < 1800, JSON.stringify(result));
  assert(result.replay >= 1850 && result.replay < 2400, JSON.stringify(result));
}

async function capture(media, path) {
  await media.screenshot({ path });
  // A decoded frame and opacity 1 do not guarantee Chromium painted the video.
  const contrast = await Bun.$`magick identify -format "%[fx:standard_deviation]" ${path}`.text();
  assert(Number(contrast) > .07, `Blank or faded frame: ${path}`);
}

async function check(browser, width, mode) {
  const still = mode === 'reduce';
  const page = await browser.newPage({ viewport: { width, height: 900 }, reducedMotion: still ? 'reduce' : 'no-preference' });
  page.setDefaultTimeout(10000);
  await page.addInitScript(watchSelection, cases);
  const errors = [];
  const requests = new Set();
  page.on('pageerror', err => errors.push(err.message));
  page.on('request', request => {
    const path = new URL(request.url()).pathname;
    if (path.startsWith('/__blender/')) requests.add(path);
  });
  for (const id of selected) {
    const [meal, step, view = 'main'] = id.split('-');
    const url = `${origin}/meals/${meal}?step=${step}&blender=${still ? 'mp4' : mode}&view=${view}`;
    const dir = `${out}/review/${id}`;
    requests.clear();
    try {
      await page.goto(url);
      const expected = still ? ['0001.png', '0105.png'] : [`clip.${mode}`];
      const media = page.locator('figure foreignObject');
      if (still) {
        await page.waitForFunction(() => {
          const images = [...document.querySelectorAll('figure foreignObject img')];
          return images.length === 2 && images.every(i => i.naturalWidth === 640 && i.naturalHeight === 400);
        });
        assert.equal(await page.locator('figure video').count(), 0);
        assert.equal(await page.locator('figure').evaluate(f => f.getAnimations({ subtree: true }).length), 0);
        await page.locator('figure').screenshot({ path: `${dir}/${width}-still.png` });
      } else {
        await page.waitForFunction(() => document.querySelector('figure video')?.currentTime > 0);
        const video = page.locator('figure video');
        assert(await video.evaluate(v => v.videoWidth === 640 && v.videoHeight === 400 &&
          v.muted && !v.loop && Math.abs(v.duration - 4.2) < .02 && !v.paused));
        const bounds = await media.boundingBox();
        assert(bounds && bounds.x >= 0 && bounds.x + bounds.width <= width && Math.abs(bounds.width / bounds.height - 1.6) < .02);
        // Sample actual decoded playback with the caption outside the crop.
        await page.waitForFunction(() => document.querySelector('figure video').currentTime >= 2.1);
        await capture(media, `${dir}/${width}-${mode}-action.png`);
        const result = page.waitForFunction(() => document.querySelector('figure video').ended)
          .then(() => capture(media, `${dir}/${width}-${mode}-result.png`));
        if (id === selected[0]) await Promise.all([result, replay(page)]);
        else await result;
      }
      assert.deepEqual([...requests].sort(), expected.map(file => `/__blender/${id}/${file}`));
      await checkStep(page, Number(step));
      if (meal === '19' && step !== '4') {
        const labels = await media.last().evaluate(layer => [...layer.closest('svg').querySelectorAll('text')]
          .filter(t => getComputedStyle(t).visibility === 'visible').map(t => t.textContent));
        assert.deepEqual(labels, step === '6' ? ['a few min'] : ['180°C', step === '11' ? '~1½ h' : '~2½ h total']);
      }
      if (id === '280-2') await checkNavigation(page);
      if (id === '19-4') {
        await page.locator(steps).nth(4).click();
        await checkStep(page, 5);
        assert.equal(await page.locator('figure foreignObject').count(), 0);
        await page.locator(svg).last().waitFor();
      }
      assert.deepEqual(await page.evaluate(() => window.flashes), []);
      assert.deepEqual(errors, []);
      console.log(width, mode, id, 'OK');
    } catch (error) {
      throw new Error(`${width} ${mode} ${url}\n${errors.join('\n')}\n${error}`, { cause: error });
    }
  }
  await page.close();
}

const browser = await launch();
try {
  await Promise.all([320, 1280].flatMap(width => ['mp4', 'webm', 'reduce'].map(mode => check(browser, width, mode))));
} finally {
  await browser.close();
}
