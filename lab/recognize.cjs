const { createWorker, PSM, OEM } = require('tesseract.js');
const fs = require('node:fs');
async function run() {
  const worker = await createWorker('eng', OEM.LSTM_ONLY,
    {langPath: __dirname, gzip: false, cacheMethod: 'none'});
  try {
    await worker.setParameters({tessedit_pageseg_mode: PSM.SINGLE_BLOCK, user_defined_dpi: '300'});
    const {data} = await worker.recognize(fs.readFileSync(process.argv[2]));
    console.log(JSON.stringify(data.text));
  } finally {
    await worker.terminate();
  }
}
run().catch(error => {console.error(error); process.exitCode = 1;});
