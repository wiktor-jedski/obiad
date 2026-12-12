import { createRequire } from 'node:module';

// Use the app's pinned Playwright and a browser with H.264 as well as VP9.
const { chromium } = createRequire(new URL('../../frontend/package.json', import.meta.url))('@playwright/test');
export const launch = () => chromium.launch({ executablePath: process.env.CHROMIUM || Bun.which('chromium') || undefined });
export const steps = 'ol li button';
export const svg = 'figure svg[viewBox="0 0 320 200"]';
