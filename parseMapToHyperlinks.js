const fs = require("fs");
const dotenv = require("dotenv");
const { parseMapSqlToVillages } = require("./ops_tools");

dotenv.config();

const targetedAlliances = ["NGHTY", "OuT", "ILUSO", "OXI"];

const villages = parseMapSqlToVillages();

const capitalsPerAlliance = {};

for (const village of villages) {
  if (village.capital && targetedAlliances.includes(village.allianceName)) {
    if (!capitalsPerAlliance[village.allianceName]) {
      capitalsPerAlliance[village.allianceName] = [];
    }
    capitalsPerAlliance[village.allianceName].push(village);
  }
}

Object.keys(capitalsPerAlliance).forEach(allianceName => {
  const list = [
    "",
    "",
    allianceName,
    "",
    ...capitalsPerAlliance[allianceName].map(
      capital =>
        `=HYPERLINK("${process.env.SERVER_URL}/position_details.php?x=${capital.xCoord}&y=${capital.yCoord}"; "${capital.playerName}")\tCap\t${capital.xCoord}\t${capital.yCoord}`
    )
  ];
  fs.writeFileSync(`./data/${allianceName}.txt`, list.join("\n"));
});
