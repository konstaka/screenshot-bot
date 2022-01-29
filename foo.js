const fs = require('fs')

const roster = `{"Rikuonhomo ": {"barcode": "llIIllllIllIIl", "type": "Roman Off", "players": "AFK, Havocc, Lyks, Karppi"}, "Osiris": {"barcode": "llIIIllllIIIIl", "type": "Roman Def", "players": "A Mush
room & Packie"}, "Hyppytyynytyydytys": {"barcode": "lIlllllllllIll", "type": "Teuton Scout/Off", "players": "Moxxi & Tapsa"}, "Chaos Crew": {"barcode": "lIllllllIIIlIl", "type": "Roman Sc
out", "players": "AFK, Kevin, J1024"}, "Cerb": {"barcode": "llIlIIllIIlIll", "type": "Roman Ghost", "players": "Cerb"}, "PAX": {"barcode": "llIlIllllIllIl", "type": "Roman Ghost", "player
s": "Basic, Och"}, "Bad Noodle": {"barcode": "llIIIllllllIll", "type": "Roman Ghost/Tech", "players": "Smile, Crupax, Natiri"}, "FuzzyMak": {"barcode": "lIIlllllIIIlIl", "type": "Gaul Def
", "players": "Fuzzy, Stephen, Makaki, Maple"}, "Tigereye": {"barcode": "llIlIIllIlIlll", "type": "Gaul Tech", "players": "Tigereye"}, "Rick Sanchez": {"barcode": "llllIlllIIllIl", "type"
: "Gaul Def/Ghost", "players": "Tempest, Petrn, Milix"}, "Ducklings": {"barcode": "lIlIIIlllIIIIl", "type": "Gaul Def", "players": "Caim, Rowena, Roel"}, "Teris": {"barcode": "lllllIlllII
lll", "type": "Gaul Def", "players": "Teris"}, "Bullremix": {"barcode": "lIlllIlllIllll", "type": "Teuton Off", "players": "Bullremix"}, "SWALLOWNATOR": {"barcode": "lIlIIIllIlIIIl", "typ
e": "Teuton Def", "players": "splintter"}, "Ajax": {"barcode": "lIlIllllIlIIll", "type": "Teuton Hybrid", "players": "Tim, Vince & Starlet"}, "Viivakoodi": {"barcode": "lIIlIllllIllll", "
type": "Gaul Def", "players": "Potkustart, Sako"}, "Anderson": {"barcode": "lIIIlIlllllIIl", "type": "Gaul Def", "players": "Alcunha"}, "Pinkie Pie": {"barcode": "llllIIllIIIlll", "type":
 "Teuton Def", "players": "Kathrine, Solidfan"}, "GG": {"barcode": "llIlIIllIIIlll", "type": "Gaul Def", "players": "Tinus, Fate & Hanhunden"}, "Buu": {"barcode": "lllllIllllllll", "type"
: "Teuton Def", "players": "Nichlas, Amaterasu, Marsh Hag, Injected Viking"}, "Good Noodle": {"barcode": "lllIlIllIlIIll", "type": "Teuton Def", "players": "Smile, Crupax, Natiri"}, "Mr S
leepy": {"barcode": "lIIllIllIlIIll", "type": "Teuton Tech/Def", "players": "Mr Sleepy"}, "BROR": {"barcode": "llllIIllIIIIll", "type": "Roman Tech", "players": "Basic, Och"}, "Zimpero":
{"barcode": "llllIlllIIIIll", "type": "Teuton Off", "players": "Zimpero"}, "Quask": {"barcode": "llIlIllllIIlIl", "type": "Gaul Def", "players": "Quask"}, "Rakkaudenkarvakolmio": {"barcod
e": "lIlIlIlllIIIll", "type": "Gaul Tech/Def", "players": "Arget"}, "Siitti\u00f6tserlassa": {"barcode": "llIIlIllIIllIl", "type": "Roman Def", "players": "Katatonia"}, "Pillupierumestari
69": {"barcode": "llIllllllIIIIl", "type": "Teuton Scout", "players": "Karpaasi"}, "SPANK YOU": {"barcode": "lIIIIIllIlllIl", "type": "Teuton Off", "players": "GoNu, Nikuzz, Aeklav"}, "ro
nin tili": {"barcode": "lIIIlIllIIIlll", "type": "Roman tech", "players": "roni"}, "Sofie_er_dejlig": {"barcode": "lllIlllllIlIll", "type": "Gaul Def", "players": "The Grim, T4ng"}, "Bean
er": {"barcode": "llIIlllllIIlll", "type": "Roman ghost/tech", "players": "Beaner, Zeger"}, "Jadsku": {"barcode": "lIlIIIllIIIIIl", "type": "Teuton Def", "players": "Jadsku, Naiminen, Epa
"}, "J\u00f6nssi": {"barcode": "llllIIllIIlIll", "type": "Teuton Def", "players": "J\u00f6nssi"}, "Pippin": {"barcode": "lIIlIlllIlIIIl", "type": "Gaul Def", "players": "Pippin"}, "Thomas
oak": {"barcode": "lllllIllllIlIl", "type": "Roman Off", "players": "Thomasoak2"}, "Fearz": {"barcode": "lIIIIIllIIllIl", "type": "Roman Off", "players": "Fearz, putsikka"}, "Svein": {"ba
rcode": "llllIllllIIlIl", "type": "Teuton Off", "players": "Svein"}, "Dumbo": {"barcode": "lIlIIIlllIllll", "type": "Teuton Off", "players": "Frozencatfish, Dumbo, Mulikka"}, "Veritas": {
"barcode": "lIIlIlllIllIIl", "type": "Roman Off", "players": "Veritasbrow, Randalfen, Bella"}, "John F. Kennedy": {"barcode": "lllIIIlllIllIl", "type": "Gaul Def", "players": "Jontsi, Kan
ki, Fisti"}, "Riku": {"barcode": "llIIllllIllIIl", "type": "Roman Off", "players": "AFK, Havocc, Lyks, Karppi"}, "TACKAN": {"barcode": "lIlllllllllIll", "type": "Teuton Scout/Off", "playe
rs": "Moxxi & Tapsa"}, "apinat": {"barcode": "lIlIIIllIIIIIl ", "type": "Teuton Def ", "players": "Jadsku, Naiminen, Epa"}, "Karpaasi": {"barcode": "llIllllllIIIIl", "type": "Teuton Scout
", "players": "Karpaasi"}, "Ganymedes": {"barcode": "lIIlIIllIIllIl", "type": "Gaul def", "players": "K\u00e4mmis, Metsamies"}}`

// fs.writeFileSync("data/roster.json", roster.replace(/\n/g, ""))

const barcodes = `{"llIIllllIllIIl": "Rikuonhomo ", "llIIIllllIIIIl": "Osiris", "lIlllllllllIll": "Hyppytyynytyydytys", "lIllllllIIIlIl": "Chaos Crew", "llIlIIllIIlIll": "Cerb", "llIlIllllIllIl": "PAX", "l
lIIIllllllIll": "Bad Noodle", "lIIlllllIIIlIl": "FuzzyMak", "llIlIIllIlIlll": "Tigereye", "llllIlllIIllIl": "Rick Sanchez", "lIlIIIlllIIIIl": "Ducklings", "lllllIlllIIlll": "Teris", "lIll
lIlllIllll": "Bullremix", "lIlIIIllIlIIIl": "SWALLOWNATOR", "lIlIllllIlIIll": "Ajax", "lIIlIllllIllll": "Viivakoodi", "lIIIlIlllllIIl": "Anderson", "llllIIllIIIlll": "Pinkie Pie", "llIlII
llIIIlll": "GG", "lllllIllllllll": "Buu", "lllIlIllIlIIll": "Good Noodle", "lIIllIllIlIIll": "Mr Sleepy", "llllIIllIIIIll": "BROR", "llllIlllIIIIll": "Zimpero", "llIlIllllIIlIl": "Quask",
 "lIlIlIlllIIIll": "Rakkaudenkarvakolmio", "llIIlIllIIllIl": "Siitti\u00f6tserlassa", "llIllllllIIIIl": "Pillupierumestari69", "lIIIIIllIlllIl": "SPANK YOU", "lIIIlIllIIIlll": "ronin tili
", "lllIlllllIlIll": "Sofie_er_dejlig", "llIIlllllIIlll": "Beaner", "lIlIIIllIIIIIl": "Jadsku", "llllIIllIIlIll": "J\u00f6nssi", "lIIlIlllIlIIIl": "Pippin", "lllllIllllIlIl": "Thomasoak",
 "lIIIIIllIIllIl": "Fearz", "llllIllllIIlIl": "Svein", "lIlIIIlllIllll": "Dumbo", "lIIlIlllIllIIl": "Veritas", "lllIIIlllIllIl": "John F. Kennedy", "lIIlIIllIIllIl": "Ganymedes"}`

// fs.writeFileSync("data/barcodes_to_names.json", barcodes.replace(/\n/g, ""))

const mapSql = JSON.parse(fs.readFileSync('data/village_data.json'))
for (const player of Object.keys(mapSql)) {
  if (player === 'lIIlIlllIllIIl'.toLowerCase()) {
    console.log(mapSql[player])
  }
}
