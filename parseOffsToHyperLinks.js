const fs = require('fs')
const dotenv = require('dotenv')
const { parseMapSqlToVillages } = require('./ops_tools')

dotenv.config()

const villages = parseMapSqlToVillages()

const offsTxt = fs.readFileSync('./data/offs.txt', 'utf-8')
const offsList = offsTxt.split('\n')

const offs = []
const offsPerAlliance = {}

for (const offRow of offsList) {
  if (offRow) {
    const village = villages.find((villa) =>
      offRow.includes(`x=${villa.xCoord}&y=${villa.yCoord} `)
    )
    if (village) {
      if (!offsPerAlliance[village.allianceName]) {
        offsPerAlliance[village.allianceName] = []
      }
      offsPerAlliance[village.allianceName].push({
        ...village,
        notes: offRow.substr(offRow.indexOf(' ') + 1),
      })
      offs.push({
        ...village,
        notes: offRow.substr(offRow.indexOf(' ') + 1),
      })
    } else {
      console.log('village not found for %s', offRow)
    }
  }
}

Object.keys(offsPerAlliance).forEach((allianceName) => {
  console.log(allianceName)
  console.log(offsPerAlliance[allianceName].length)
  const list = [
    '',
    '',
    allianceName,
    '',
    ...offsPerAlliance[allianceName].map(
      (off) =>
        `=HYPERLINK("${process.env.SERVER_URL}/karte.php?x=${off.xCoord}&y=${off.yCoord}"; "${off.playerName}")\tOff\t${off.xCoord}\t${off.yCoord}\t15.00.00\t\t\t${off.notes}`
    ),
  ]
  fs.writeFileSync(`./data/${allianceName}_offs.txt`, list.join('\n'))
})

fs.writeFileSync(
  './data/offs_hyperlinks.txt',
  offs
    .map(
      (off) =>
        `=HYPERLINK("${process.env.SERVER_URL}/karte.php?x=${off.xCoord}&y=${off.yCoord}"; "${off.playerName}")\tOff\t${off.xCoord}\t${off.yCoord}\t15.00.00\t${off.notes}`
    )
    .join('\n')
)
