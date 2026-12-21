const fs = require('node:fs')
const candidates = [
 process.env.CHROME_PATH,
 '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
 '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
 (process.env.PROGRAMFILES || 'C:/Program Files') + '/Google/Chrome/Application/chrome.exe',
]
const browser = candidates.find(p => p && fs.existsSync(p))
if (!browser) throw Error('Set CHROME_PATH to your Chrome/Chromium executable.')
module.exports = browser
