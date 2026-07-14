const puppeteer = require('puppeteer');
const fs = require('fs');

(async () => {
  try {
      const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
      const page = await browser.newPage();
      await page.setViewport({ width: 1200, height: 1000, deviceScaleFactor: 2 });
      
      const mmd1 = fs.readFileSync('list_dynamic_array.mmd', 'utf8');
      const mmd2 = fs.readFileSync('dict_hash_table.mmd', 'utf8');
      const mmd3 = fs.readFileSync('stack_heap_memory.mmd', 'utf8');
      
      const html = `
        <!DOCTYPE html>
        <html>
        <head>
          <style>body { background-color: #0f172a; margin: 0; padding: 20px; }</style>
        </head>
        <body>
          <div id="m1" class="mermaid">${mmd1}</div>
          <br><br><br>
          <div id="m2" class="mermaid">${mmd2}</div>
          <br><br><br>
          <div id="m3" class="mermaid">${mmd3}</div>
          <script type="module">
            import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
            mermaid.initialize({ startOnLoad: true, theme: 'dark' });
          </script>
        </body>
        </html>
      `;
      
      // Let's add a listener for console errors to catch syntax issues
      page.on('console', msg => {
        if (msg.type() === 'error') console.error('PAGE ERROR:', msg.text());
      });

      await page.setContent(html, { waitUntil: 'networkidle0' });
      
      // Wait for SVGs to render (wait for the `<svg>` element inside each div)
      // The old script failed if there was a syntax error, it rendered a <svg> with an error message instead!
      // But we fixed the syntax errors, so it should render the actual diagrams now.
      await page.waitForSelector('#m1 svg');
      await page.waitForSelector('#m2 svg');
      await page.waitForSelector('#m3 svg');
      
      const el1 = await page.$('#m1 svg');
      await el1.screenshot({ path: 'diagrams/list_dynamic_array.png' });
      
      const el2 = await page.$('#m2 svg');
      await el2.screenshot({ path: 'diagrams/dict_hash_table.png' });
      
      const el3 = await page.$('#m3 svg');
      await el3.screenshot({ path: 'diagrams/stack_heap_memory.png' });
      
      await browser.close();
      console.log("Successfully generated PNGs from Mermaid.");
  } catch(e) {
      console.error(e);
  }
})();
