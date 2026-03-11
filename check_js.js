const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  page.on('console', msg => console.log('PAGE LOG:', msg.text()));
  page.on('pageerror', error => console.log('error:', error.message));
  await page.goto('http://localhost:8080/index.html', { waitUntil: 'load' });
  await browser.close();
})();
