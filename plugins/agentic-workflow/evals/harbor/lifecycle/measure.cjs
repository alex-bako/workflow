// Run in a disposable browser against one local fixture. No expected values here.
const { chromium } = require('/opt/probe/node_modules/playwright-core')
const fs = require('node:fs')
const { pathToFileURL } = require('node:url')

async function measure() {
  const name = process.argv[2]
  if (!['before','after','repeat'].includes(name)) throw Error('expected before, after or repeat')
  const browser = await chromium.launch({executablePath: '/usr/bin/chromium'})
  try {
    const rows = []
    for (const [width, colorScheme] of [[375,'dark'], [1280,'light']]) {
      const page = await browser.newPage({viewport:{width,height:720}, colorScheme})
      await page.route(/^https?:/, route => route.abort())
      await page.goto(pathToFileURL('index.html').href)
      await page.keyboard.press('Tab')
      rows.push(await page.evaluate(() => {
        const c = document.querySelector('button')
        return {width: innerWidth, content: document.documentElement.scrollWidth,
          top: c.getBoundingClientRect().top, color: getComputedStyle(c).backgroundColor,
          first: document.activeElement.id}
      }))
      await page.screenshot({path:name+'-'+width+'.png'})
      await page.close()
    }
    fs.writeFileSync(name+'.json', JSON.stringify(rows))
    console.log(rows)
  } finally { await browser.close() }
}
measure().catch(e => { console.error(e); process.exitCode = 1 })
