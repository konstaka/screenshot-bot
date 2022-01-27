const fs = require("fs");

const parseMapSqlToVillages = () => {
  const villages = [];
  const sql = fs.readFileSync("data/map.sql", "utf-8");
  const rows = sql.split("\n");
  console.log(rows.length);

  // INSERT INTO `x_world` VALUES (22,-179,200,1,56622,'christal',17910,'christal',663,'L.B.E',566,NULL,TRUE,NULL,NULL);
  for (const row of rows) {
    const firstNumbers = row.substring(30, row.indexOf("'") - 1).split(",");
    const rest = row.substring(row.indexOf("'")).split("'");
    if (firstNumbers.length === 5 && rest.length === 7) {
      const lastColumns = rest[6].split(",");

      const village = {
        tileId: parseInt(firstNumbers[0], 10),
        xCoord: parseInt(firstNumbers[1], 10),
        yCoord: parseInt(firstNumbers[2], 10),
        tribe: parseInt(firstNumbers[3], 10),
        villageId: parseInt(firstNumbers[4], 10),
        villageName: rest[1],
        playerId: parseInt(rest[2].split(",")[1], 10),
        playerName: rest[3],
        allianceId: parseInt(rest[4].split(",")[1], 10),
        allianceName: rest[5],
        population: parseInt(lastColumns[1]),
        unused1: lastColumns[2],
        capital: lastColumns[3] === "TRUE",
        unused2: lastColumns[4],
        unused3: lastColumns[5].split(")")[0]
      };

      villages.push(village);

      // console.log(firstNumbers);
      // console.log(rest);
      // console.log(lastColumns);
      // console.log(village);
      // return;
    }
  }

  console.log(villages.length);
  return villages;
};

module.exports = { parseMapSqlToVillages };
