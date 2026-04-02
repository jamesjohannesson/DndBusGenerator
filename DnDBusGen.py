#! python
import sys
import random

def Community (commnum):
  match commnum:
    case 0: return 'Hamlet'
    case 1: return 'Village'
    case 2: return 'Village - Large'
    case 3: return 'Town - Small'
    case 4: return 'Town - Medium'
    case 5: return 'Town - Large'
    case 6: return 'City - Small'
    case 7: return 'City - Large'

def TavernOwner (TavernOwnerNum):
   match TavernOwnerNum:
        case _ if 0 < TavernOwnerNum <= 80: return 'Human' 
        case _ if 81 <= TavernOwnerNum <= 86: return 'Elf'
        case _ if 87 <= TavernOwnerNum <= 92: return 'Dwarf'
        case _ if 93 <= TavernOwnerNum <= 97: return 'Half-Elf'
        case _ if 98 <= TavernOwnerNum <= 99: return 'Halfling'
        case 100: return 'Half-Orc/Drow/Gnome/Tiefling/Dragonborn - DM Choice'


def OwnerRaceVillage (OwnerRaceNumVill):
   match OwnerRaceNumVill:
        case _ if 0 < OwnerRaceNumVill <= 85: return 'Human' 
        case _ if 86 <= OwnerRaceNumVill <= 90: return 'Elf'
        case _ if 91 <= OwnerRaceNumVill <= 94: return 'Dwarf'
        case _ if 95 <= OwnerRaceNumVill <= 97: return 'Half-Elf'
        case _ if 98 <= OwnerRaceNumVill <= 99: return 'Halfling'
        case 100: return 'Half-Orc/Drow/Gnome/Tiefling/Dragonborn - DM Choice'

def OwnerRaceTown (OwnerRaceNumTown):
   match OwnerRaceNumTown:
        case _ if 0 < OwnerRaceNumTown <= 65: return 'Human' 
        case _ if 66 <= OwnerRaceNumTown <= 75: return 'Elf'
        case _ if 76 <= OwnerRaceNumTown <= 83: return 'Dwarf'
        case _ if 84 <= OwnerRaceNumTown <= 90: return 'Half-Elf'
        case _ if 91 <= OwnerRaceNumTown <= 94: return 'Halfling'
        case _ if 95 <= OwnerRaceNumTown <= 97: return 'Half-Orc'
        case _ if 98 <= OwnerRaceNumTown <= 99: return 'Gnome'
        case 100: return 'Tiefling/Dragonborn/Drow - Roll D3 to determine race'

def OwnerRaceCity(OwnerRaceNumCity):
   match OwnerRaceNumCity:
        case _ if 0 < OwnerRaceNumCity <= 55: return 'Human' 
        case _ if 56 <= OwnerRaceNumCity <= 67: return 'Elf'
        case _ if 68 <= OwnerRaceNumCity <= 77: return 'Dwarf'
        case _ if 78 <= OwnerRaceNumCity <= 85: return 'Half-Elf'
        case _ if 86 <= OwnerRaceNumCity <= 90: return 'Halfling'
        case _ if 91 <= OwnerRaceNumCity <= 94: return 'Halfling'
        case _ if 95 <= OwnerRaceNumCity <= 97: return 'Gnome'
        case 98: return 'Tiefling'
        case 99: return 'Dragonborn'
        case 100: return 'Drow'

def GodType (GodTypeNum):
  match GodTypeNum:
      case 1: return 'Sun/Light'
      case 2: return 'War/Protection'
      case 3: return 'Life/Healing'
      case 4: return 'Death/Grave'
      case 5: return 'Knowledge/Lore'
      case 6: return 'Trickery/Mischief'
      case 7: return 'Nature/Hunt'
      case 8: return 'Sea/Storm'
      case 9: return 'Love/Beauty'
      case 10: return 'Forge/Craft'
      case 11: return 'Magic/Arcana'
      case 12: return 'DM Choice'      

def TempleVillage (VillTempNum):
  match VillTempNum:
      case _ if 1 <= VillTempNum <= 10: return 'No Temple - Small Shrine or Roadside Altar'
      case _ if 11 <= VillTempNum <= 17: return ('One Temple: ' + GodType(random.randint(1,12)))
      case _ if 18 <= VillTempNum <= 20: return ('Two Temples (if duplicates make the temple larger and a village focus): ' + GodType (random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)))

def TempleTown (TownTempNum):
  match TownTempNum:
      case _ if 1 <= TownTempNum <= 5: return 'No Temple - Small Shrine or Roadside Altar'
      case _ if 6 <= TownTempNum <= 16: return ('One Temple: ' + GodType(random.randint(1,12)))
      case _ if 17 <= TownTempNum <= 19: return ('Two Temples (if duplicates make the temple larger and a community focus): ' + GodType (random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)))
      case 20: return ('Three Temples (if duplicates make the temple larger and a community focus): ' + GodType (random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)))

def TempleCity (CityTempNum):
  match CityTempNum:
      case _ if 1 <= CityTempNum <= 2: return 'No Temple - Small Shrine or Roadside Altar'
      case _ if 3 <= CityTempNum <= 12: return ('One Temple: ' + GodType(random.randint(1,12)))
      case _ if 13 <= CityTempNum <= 18: return ('Two Temples (if duplicates make the temple larger and a community focus): ' + GodType (random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)))
      case _ if 19 <= CityTempNum <= 20: return ('Three Temples (if duplicates make the temple larger and a community focus): ' + GodType (random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)) + ' and ' + GodType(random.randint(1,12)))


def WallType(wallnum):
  match wallnum:
    case 0: 
        if random.randint(1,2) == 1:
           return 'Earth Wall - 15 feet high 30 feet thick'
        else:
           return 'Earth Wall - 20 feet high 40 feet thick'
    case 1:
        if random.randint(1,2) == 1:
           return 'Earth Wall - 30 feet high 60 feet thick'
        else:
           return 'Wood Wall - 12 feet high 3 feet thick'
    case 2:
        if random.randint(1,2) == 1:
           return 'Wood Wall - 12 feet high 3 feet thick'
        else:
           return 'Wood Wall - 20 feet high 5 feet thick'
    case 3:
        if random.randint(1,2) == 1:
           return 'Brick Wall - 16 feet high 4 feet thick'
        else:
           return 'Brick Wall - 32 feet high 8 feet thick'
    case 4:
        if random.randint(1,2) == 1:
           return 'Brick Wall - 32 feet high 8 feet thick'
        else:
           return 'Stone Wall - 12 feet high 4 feet thick'
    case 5:
        if random.randint(1,2) == 1:
           return 'Stone Wall - 12 feet high 4 feet thick'
        else:
           return 'Stone Wall - 24 feet high 8 feet thick'
    case 6:
        if random.randint(1,2) == 1:
           return 'Stone Wall - 24 feet high 8 feet thick'
        else:
           return 'Stone Wall - 36 feet high 12 feet thick'

    case 7:        
        if random.randint(1,2) == 1:
           return 'Stone Wall - 40 feet high 15 feet thick'
        else:
           return 'Marble Wall - 30 feet high 10 feet thick'
    
    
def Population (popnum):
  match popnum:
    case 0: return random.randint(50,250)
    case 1: return random.randint(200,500)
    case 2: return random.randint(500,1000)
    case 3: return random.randint(500,2000)
    case 4: return random.randint(2000,5000)
    case 5: return random.randint(5000,10000)
    case 6: return random.randint(10000,20000)
    case 7: return random.randint(15000,30000)
def ShopOwners (shopnum):
  match shopnum:    
    case 0: return random.randint(0,1)
    case 1: return random.randint(1,3)
    case 2: return random.randint(3,10)
    case 3: return random.randint(4,20)
    case 4: return random.randint(20,50)
    case 5: return random.randint(50,100)
    case 6: return random.randint(100,150)
    case 7: return random.randint(150,250)

def WallChar (wallcharnum):
  match wallcharnum:
    case 1: return 'Secret Gate'
    case 2: return 'Stained'
    case 3: return 'Carved'
    case 4: return 'Batter - 3 to 18 inches in height' 
    case 5: return 'Spiked/Pointed top'
    case 6: return 'Spiked/Pointed top'
    case 7: return 'Castellated'
    case 8: return 'Arrow Slits/Pits'
    case 9: return 'Crumbling'
    case 10: return 'Canteilevered Platforms'
    case 11: return 'Parapets'
    case 12: return 'Glass embedded'
    case 13: return 'Overgrown'
    case 14: return 'Dry Ditch'
    case 15: return 'Moat'
    case 16: return 'Iron reinforced'
    case 17: return 'Magically reinforced'
    case 18: return 'Small Gates'
    case 19: return 'Gate Tower'
    case 20: return 'Multiple Gate Towers'

def WallDef (walldefnum):
  match walldefnum:
    case 1: return 'None'
    case 2: return 'Taboo Symbols'
    case 3: return 'Multiple Crossbows'
    case 4: return 'Iron Pellets' 
    case 5: return 'Spear Traps'
    case 6: return 'Arrow Traps'
    case 7: return 'Nets'
    case 8: return 'Gas Spheres'
    case 9: return 'Tar Pits'
    case 10: return 'Mirrors'
    case 11: return 'Watch Creatures'
    case 12: return 'Pits'
    case 13: return 'Magically Protected'
    case 14: return 'Stones'
    case 15: return 'Catapult'
    case 16: return 'Oragre'
    case 17: return 'Trebuchet'
    case 18: return 'Dart Throwers'
    case 19: return 'Molotovs/Greek Fire'
    case 20: return 'Cauldrons'

def get_patron_profession (patronprefnum):
  match patronprefnum:
    case 1: return 'Actor'
    case 2: return 'Adventurer - Explorer'
    case 3: return 'Alchemist'
    case 4: return 'Archeologist' 
    case 5: return 'Adventurer - Archer'
    case 6: return 'Architect'
    case 7: return 'Archivist'
    case 8: return 'Armourer - Bladesmith'
    case 9: return 'Artificer'
    case 10: return 'Assassin'
    case 11: return 'Astrologer'
    case 12: return 'Athlete - Wrestler'
    case 13: return 'Athlete - Boxer'
    case 14: return 'Auctioneer'
    case 15: return 'Balladeer'
    case 16: return 'Bar Owner'
    case 17: return 'Bartender'
    case 18: return 'Lawyer'
    case 19: return 'Bathmaster'
    case 20: return 'Beachcomber'
    case 21: return 'Beekeeper'
    case 22: return 'Blacksmith'
    case 23: return 'Former Slave'
    case 24: return 'Bookkeeper'
    case 25: return 'Bookseller'
    case 26: return 'Botanist'
    case 27: return 'Brewer'
    case 28: return 'Vinter'
    case 29: return 'Carpenter'
    case 30: return 'Mason'
    case 31: return 'Butcher'
    case 32: return 'Calligrapher'
    case 33: return 'Map-maker'
    case 34: return 'Musician'
    case 35: return 'Moneychanger'
    case 36: return 'Charioteer'
    case 37: return 'Stone-worker'
    case 38: return 'Chronicler'
    case 39: return 'Clergyman'
    case 40: return 'Cobbler'
    case 41: return 'Minter'
    case 42: return 'Magician - Conjurer'
    case 43: return 'Coopersmith'
    case 44: return 'Cryptographer'
    case 45: return 'Crystal Merchant'
    case 46: return 'Entertainer - Dancer'
    case 47: return 'Dressmaker'
    case 48: return 'Engraver'
    case 49: return 'Sculpter'
    case 50: return 'Entertainer - Musician'
    case 51: return 'Falconer'
    case 52: return 'Farmer'
    case 53: return 'Goldsmith'
    case 54: return 'Fisherman'
    case 55: return 'Gardener'
    case 56: return 'Furrier'
    case 57: return 'Jeweler'
    case 58: return 'Gemcutter'
    case 59: return 'Glassblower'
    case 60: return 'Hatter'
    case 61: return 'Hawker'
    case 62: return 'Schoolmaster'
    case 63: return 'Herbalist'
    case 64: return 'Historian'
    case 65: return 'Hunter'
    case 66: return 'Fortune Teller'
    case 67: return 'Importer'
    case 68: return 'Interpreter'
    case 69: return 'Juggler'
    case 70: return 'Knight'
    case 71: return 'Locksmith'
    case 72: return 'Mariner'
    case 73: return 'Mason'
    case 74: return 'Merchandiser'
    case 75: return 'Minter'
    case 76: return 'Entertainer - Minstrel'
    case 77: return 'Navigator'
    case 78: return 'Necromancer'
    case 79: return 'Painter'
    case 80: return 'Pawnbroker - Magic Items'
    case 81: return 'Perfumer'
    case 82: return 'Potter'
    case 83: return 'Philsopher'
    case 84: return 'Former Prostitute'
    case 85: return 'Quartermaster'
    case 86: return 'Rancher'
    case 87: return 'Sage'
    case 88: return 'Sailor - Captain'
    case 89: return 'Schoolteacher'
    case 90: return 'Sculpter'
    case 91: return 'Bulter'
    case 92: return 'Lady in Waiting'
    case 93: return 'Shipwright'
    case 94: return 'Slaver'
    case 95: return 'Soldier'
    case 96: return 'Seer'
    case 97: return 'Sorcerer'
    case 98: return 'Spy'
    case 99: return 'Entertainer - Storyteller'
    case 100: return 'Tailor'
    case 101: return 'Tanner'
    case 102: return 'Taxidermist'
    case 103: return 'Tinker'
    case 104: return 'Toolmaker'
    case 105: return 'Tracker'
    case 106: return 'Torturer'
    case 107: return 'Trader'
    case 108: return 'Transporter'
    case 109: return 'Trapper'
    case 110: return 'Traveller'
    case 111: return 'Entertainer - Tumberler'
    case 112: return 'Undertaker'
    case 113: return 'Wanderer'
    case 114: return 'Worshiper'




def BusinessType (busnum):
  match busnum:
    case 1: return 'Accountant'
    case 2: return 'Alchemist'
    case 3: return 'Animal Dealer'
    case 4: return 'Animal Trainer' 
    case 5: return 'Apothecary'
    case 6: return 'Bait Shop'
    case 7: return 'Bakery'
    case 8: return 'Bank'
    case 9: return 'Barber'
    case 10: return 'Barrelwright'
    case 11: return 'Bathhouse'
    case 12: return 'Beautician'
    case 13: return 'Bindery'
    case 14: return 'Book Shop'
    case 15: return 'Bordello'
    case 16: return 'Bowyer'
    case 17: return 'Brass Worker'
    case 18: return 'Brewery'
    case 19: return 'Brush/Broom Maker'
    case 20: return 'Builder'
    case 21: return 'Butcher'
    case 22: return 'Cabinet Maker'
    case 23: return 'Candy Shop'
    case 24: return 'Carpenter'
    case 25: return 'Carpet Maker'
    case 26: return 'Cartographer'
    case 27: return 'Chandler'
    case 28: return 'Cheese Shop'
    case 29: return 'Cobbler'
    case 30: return 'Cooper'
    case 31: return 'Customs House'
    case 32: return 'Dagger Shop'
    case 33: return 'Dairy'
    case 34: return 'Distillery'
    case 35: return 'Engineer'
    case 36: return 'Fabric Shop'
    case 37: return 'Farmers Market'
    case 38: return 'Financer/Lender'
    case 39: return 'Fishmonger'
    case 40: return 'Fletcher'
    case 41: return 'Florist'
    case 42: return 'Forger/Notary'
    case 43: return 'Foundry'
    case 44: return 'Freight Company'
    case 45: return 'Furniture Maker'
    case 46: return 'Fortune Teller'
    case 47: return 'Furrier'
    case 48: return 'Gambling House'
    case 49: return 'Gem Cutter'
    case 50: return 'Glass Blower'
    case 51: return 'Granary'
    case 52: return 'Healer'
    case 53: return 'Herbalist'
    case 54: return 'Inn'
    case 55: return 'Jeweler'
    case 56: return 'Kiln'
    case 57: return 'Lamp and Oil Shop'
    case 58: return 'Lapidary'
    case 59: return 'Lawyer'
    case 60: return 'Goldsmith'
    case 61: return 'Leatherworker'
    case 62: return 'Limner'
    case 63: return 'Locksmith'
    case 64: return 'Lumber Dealer'
    case 65: return 'Magic Shop'
    case 66: return 'Mason'
    case 67: return 'Metalsmith'
    case 68: return 'Mill'
    case 69: return 'Money Changer'
    case 70: return 'Music Shop'
    case 71: return 'Painter'
    case 72: return 'Perfumer'
    case 73: return 'Potter'
    case 74: return 'Rope Maker'
    case 75: return 'Sage'
    case 76: return 'Sail Maker'
    case 77: return 'Seamstress'
    case 78: return 'Scribe'
    case 79: return 'Silversmith'
    case 80: return 'Slaughter House'
    case 81: return 'Soap Maker'
    case 82: return 'Stable'
    case 83: return 'Sword Shop'
    case 84: return 'Tack Shop'
    case 85: return 'Tailor'
    case 86: return 'Tannery'
    case 87: return 'Tavern'
    case 88: return 'Taxidermist'
    case 89: return 'Thatcher'
    case 90: return 'Tinker'
    case 91: return 'Tool Maker'
    case 92: return 'Toy Shop'
    case 93: return 'Trading Post'
    case 94: return 'Undertaker'
    case 95: return 'Wainwright'
    case 96: return 'Warehouse'
    case 97: return 'Weaver'
    case 98: return 'Weaponsmith'
    case 99: return 'Wheelwright'
    case 100: return 'Woodcarver'


def TownPrefix (prefnum):
  match prefnum:
    case 1: return 'Amble'
    case 2: return 'Auld'
    case 3: return 'Acre'
    case 4: return 'Abbots'
    case 5: return 'Aber'
    case 6: return 'Avon'
    case 7: return 'Axe'
    case 8: return 'Ash(en)'
    case 9: return 'Abbey'
    case 10: return 'Amber'
    case 11: return 'Bright'
    case 12: return 'Black'
    case 13: return 'Blue'
    case 14: return 'Brown'
    case 15: return 'Bridge'
    case 16: return 'Bronze'
    case 17: return 'Brass'
    case 18: return 'Birch'
    case 19: return 'Berry'
    case 20: return 'Bull'
    case 21: return 'Burning'
    case 22: return 'Brink'
    case 23: return 'Bloom'
    case 24: return 'Buck'
    case 25: return 'Bliss'
    case 26: return 'Brick'
    case 27: return 'Boon'
    case 28: return 'Baron'
    case 29: return 'Barren'
    case 30: return 'Back'
    case 31: return 'Bid'
    case 32: return 'Burnt'
    case 33: return 'Bond'
    case 34: return 'Bryn'
    case 35: return 'Barrow'
    case 36: return 'Bur'
    case 37: return 'Bolt'
    case 38: return 'Bald'
    case 39: return 'Bleeding'
    case 40: return 'Bessed'
    case 41: return 'Bee'
    case 42: return 'Bear'
    case 43: return 'Bell'
    case 44: return 'Battle'
    case 45: return 'Bath'
    case 46: return 'Box'
    case 47: return 'Bow'
    case 48: return 'Bird'
    case 49: return 'Bad'
    case 50: return 'Bag'
    case 51: return 'Apple'
    case 52: return 'Ant'
    case 53: return 'Armor'
    case 54: return 'Arrow'
    case 55: return 'Altar'
    case 56: return 'Art'
    case 57: return 'Azure'
    case 58: return 'Bard(s)'
    case 59: return 'Barn'
    case 60: return 'Big'
    case 61: return 'Bray'
    case 62: return 'Brae'
    case 63: return 'Crow(s)'
    case 64: return 'Castle'
    case 65: return 'Crook'
    case 66: return 'Carrick'
    case 67: return 'Carn'
    case 68: return 'Chip'
    case 69: return 'Concealled'
    case 70: return 'Coate'
    case 71: return 'Covetous'
    case 72: return 'Charl'
    case 73: return 'Can'
    case 74: return 'Cam'
    case 75: return 'Creake'
    case 76: return 'Crick'
    case 77: return 'Crescent'
    case 78: return 'Cut(ting)'
    case 79: return 'Cape'
    case 80: return 'Cold'
    case 81: return 'Close'
    case 82: return 'Cave'
    case 83: return 'Center'
    case 84: return 'Chapel'
    case 85: return 'Crystal'
    case 86: return 'Coral'
    case 87: return 'Clay'
    case 88: return 'Clover'
    case 89: return 'Copper'
    case 90: return 'Cloud'
    case 91: return 'Cedar'
    case 92: return 'Corn'
    case 93: return 'Candle'
    case 94: return 'Clear'
    case 95: return 'Channel'
    case 96: return 'Dim'
    case 97: return 'Diamond'
    case 98: return 'Dry'
    case 99: return 'Dark'
    case 100: return 'Cherry'
    case 101: return 'Drowning'
    case 102: return 'Deer'
    case 103: return 'Day'
    case 104: return 'Dover'
    case 105: return 'Double'
    case 106: return 'Deaf'
    case 107: return 'Dead'
    case 108: return 'Diver'
    case 109: return 'Dole'
    case 110: return 'Druid'
    case 111: return 'Duck'
    case 112: return 'Dripping'
    case 113: return 'Damp'
    case 114: return 'Dray'
    case 115: return 'Dank'
    case 116: return 'Don'
    case 117: return 'Dart'
    case 118: return 'Devil'
    case 119: return 'Dour'
    case 120: return 'Den'
    case 121: return 'Dove'
    case 122: return 'Drum'
    case 123: return 'Dirty'
    case 124: return 'Dragon'
    case 125: return 'Dwarf'
    case 126: return 'Eden'
    case 127: return 'Eye'
    case 128: return 'Enchanted'
    case 129: return 'Eerie'
    case 130: return 'East'
    case 131: return 'Edge'
    case 132: return 'Emerald'
    case 133: return 'Elm'
    case 134: return 'Evil'
    case 135: return 'Ever'
    case 136: return 'Ered'
    case 137: return 'Elk'
    case 138: return 'Elf'
    case 139: return 'Far'
    case 140: return 'Fair'
    case 141: return 'Flying'
    case 142: return 'Fire'
    case 143: return 'Fond'
    case 144: return 'Free(d)'
    case 145: return 'Friend(s)'
    case 146: return 'Four'
    case 147: return 'Fog'
    case 148: return 'Fang'
    case 149: return 'Fell'
    case 150: return 'Foal'
    case 151: return 'Fore'
    case 152: return 'Frost'
    case 153: return 'Father'
    case 154: return 'Flat'
    case 155: return 'First'
    case 156: return 'Fall'
    case 157: return 'Forest'
    case 158: return 'Faithful'
    case 159: return 'Fruitful'
    case 160: return 'Fleet'
    case 161: return 'Green'
    case 162: return 'Gold(en)'
    case 163: return 'Glass'
    case 164: return 'Garnet'
    case 165: return 'Goat'
    case 166: return 'Grey'
    case 167: return 'Grand'
    case 168: return 'Glacier'
    case 169: return 'Giant(s)'
    case 170: return 'Granite'
    case 171: return 'Gas'
    case 172: return 'Good'
    case 173: return 'Glory'
    case 174: return 'Gloss'
    case 175: return 'Gruesome'
    case 176: return 'Guardian'
    case 177: return 'Garth'
    case 178: return 'Glen'
    case 179: return 'God'
    case 180: return 'Great'
    case 181: return 'Guild'
    case 182: return 'Growling'
    case 183: return 'Hot'
    case 184: return 'High'
    case 185: return 'Hazel'
    case 186: return 'Hart'
    case 187: return 'Hickory'
    case 188: return 'Honey'
    case 189: return 'Horn'
    case 190: return 'Horse'
    case 191: return 'Hag'
    case 192: return 'Hook'
    case 193: return 'Heart'
    case 194: return 'Hind'
    case 195: return 'Harbor'
    case 196: return 'Hazy'
    case 197: return 'Honor'
    case 198: return 'Hoop'
    case 199: return 'Hammer'
    case 200: return 'Hard'
    case 201: return 'Hope'
    case 202: return 'Hog(s)'
    case 203: return 'Hyde'
    case 204: return 'Hydra'
    case 205: return 'Hungry'
    case 206: return 'Happy'
    case 207: return 'Harpy'
    case 208: return 'Huge'
    case 209: return 'Handy'
    case 210: return 'Iron'
    case 211: return 'Ice(y)'
    case 212: return 'Ivy'
    case 213: return 'Ivory'
    case 214: return 'Ink'
    case 215: return 'Inn'
    case 216: return 'Infid'
    case 217: return 'Infested'
    case 218: return 'Infant'
    case 219: return 'Javelin'
    case 220: return 'Jade'
    case 221: return 'Jewels'
    case 222: return 'Jealous'
    case 223: return 'Joyful'
    case 224: return 'Jinx'
    case 225: return 'Kennel'
    case 226: return 'Knock'
    case 227: return 'King(s)'
    case 228: return 'Key'
    case 229: return 'Lusty'
    case 230: return 'Lovelorn'
    case 231: return 'Lune'
    case 232: return 'Llan'
    case 233: return 'Lyn'
    case 234: return 'Loose'
    case 235: return 'Lovely'
    case 236: return 'Law'
    case 237: return 'Lazy'
    case 238: return 'Lame'
    case 239: return 'Legion'
    case 240: return 'Las'
    case 241: return 'Little'
    case 242: return 'Left'
    case 243: return 'Living'
    case 244: return 'Lake'
    case 245: return 'Lizard'
    case 246: return 'Lion'
    case 247: return 'Lance'
    case 248: return 'Laurel'
    case 249: return 'Long'
    case 250: return 'Late'
    case 251: return 'Luck'
    case 252: return 'Last'
    case 253: return 'Lew'
    case 254: return 'Live'
    case 255: return 'Light'
    case 256: return 'Lime'
    case 257: return 'Middle'
    case 258: return 'Mount'
    case 259: return 'Marble'
    case 260: return 'Maple'
    case 261: return 'Mate'
    case 262: return 'Math'
    case 263: return 'Mad'
    case 264: return 'Miller'
    case 265: return 'Mean'
    case 266: return 'May'
    case 267: return 'Mine'
    case 268: return 'Mynd'
    case 269: return 'Mel'
    case 270: return 'Mal'
    case 271: return 'Maiden'
    case 272: return 'Marsh'
    case 273: return 'Monk'
    case 274: return 'Murky'
    case 275: return 'Muddy'
    case 276: return 'Myst'
    case 277: return 'Magic'
    case 278: return 'Manor'
    case 279: return 'New'
    case 280: return 'Nack'
    case 281: return 'Nomad'
    case 282: return 'North'
    case 283: return 'Night'
    case 284: return 'Near'
    case 285: return 'Nether'
    case 286: return 'Noble'
    case 287: return 'Never'
    case 288: return 'Nor'
    case 289: return 'Old'
    case 290: return 'Orange'
    case 291: return 'Ox(en)'
    case 292: return 'Oak(en)'
    case 293: return 'One'
    case 294: return 'Open'
    case 295: return 'Over'
    case 296: return 'Out'
    case 297: return 'Odd'
    case 298: return 'Pack'
    case 299: return 'Peel'
    case 300: return 'Pad'
    case 301: return 'Pleasant'
    case 302: return 'Pure'
    case 303: return 'Pen'
    case 304: return 'Pearl'
    case 305: return 'Pine'
    case 306: return 'Pale'
    case 307: return 'Past'
    case 308: return 'Placid'
    case 309: return 'Plaq'
    case 310: return 'Plow'
    case 311: return 'Prince'
    case 312: return 'Quick'
    case 313: return 'Quiet'
    case 314: return 'Quarry'
    case 315: return 'Queen(s)'
    case 316: return 'Rising'
    case 317: return 'Rogue(s)'
    case 318: return 'Ridge'
    case 319: return 'Right'
    case 320: return 'Rain(ing)'
    case 321: return 'Rainy'
    case 322: return 'Ruby'
    case 323: return 'Ram'
    case 324: return 'Rush'
    case 325: return 'Rich'
    case 326: return 'Rare'
    case 327: return 'Rubble'
    case 328: return 'Running'
    case 329: return 'Round'
    case 330: return 'Rabid'
    case 331: return 'Rake'
    case 332: return 'Rebel'
    case 333: return 'Red'
    case 334: return 'Rye'
    case 335: return 'South'
    case 336: return 'Sickle'
    case 337: return 'Straight'
    case 338: return 'Stark'
    case 339: return 'Side'
    case 340: return 'Stead'
    case 341: return 'Silver'
    case 342: return 'Slate'
    case 343: return 'Soft'
    case 344: return 'Swarthy'
    case 345: return 'Sun(ny)'
    case 346: return 'Satin'
    case 347: return 'Scrub'
    case 348: return 'Small'
    case 349: return 'Sylvan'
    case 350: return 'Spider'
    case 351: return 'Sleep(y)'
    case 352: return 'Spot'
    case 353: return 'Sand'
    case 354: return 'Smoke'
    case 355: return 'Saddle'
    case 356: return 'Seek'
    case 357: return 'Slave'
    case 358: return 'Sill'
    case 359: return 'Sea'
    case 360: return 'Sugar'
    case 361: return 'Sear'
    case 362: return 'Shrink'
    case 363: return 'Salt'
    case 364: return 'Storm'
    case 365: return 'Smite'
    case 366: return 'She'
    case 367: return 'Sabre'
    case 368: return 'Sword'
    case 369: return 'Shield'
    case 370: return 'Suffering'
    case 371: return 'Shadow'
    case 372: return 'Swine'
    case 373: return 'Sunder'
    case 374: return 'Stan'
    case 375: return 'Stained'
    case 376: return 'Stock'
    case 377: return 'Stoke'
    case 378: return 'Stow'
    case 379: return 'Street'
    case 380: return 'Swallow'
    case 381: return 'Shaft'
    case 382: return 'Swan'
    case 383: return 'Since'
    case 384: return 'Strain'
    case 385: return 'Stink'
    case 386: return 'Saffron'
    case 387: return 'Saint'
    case 388: return 'Satyr'
    case 389: return 'Savage'
    case 390: return 'Temple'
    case 391: return 'Sailor'
    case 392: return 'Sweet'
    case 393: return 'Sacred'
    case 394: return 'Tower'
    case 395: return 'Trusted'
    case 396: return 'Tunnel'
    case 397: return 'Troubled'
    case 398: return 'Tremble'
    case 399: return 'Thrash'
    case 400: return 'Tiger'
    case 401: return 'Trek'
    case 402: return 'Time'
    case 403: return 'Tame'
    case 404: return 'Top'
    case 405: return 'Trans'
    case 406: return 'Tri'
    case 407: return 'Tug'
    case 408: return 'Tusk'
    case 409: return 'Twin'
    case 410: return 'True'
    case 411: return 'Upper'
    case 412: return 'Up'
    case 413: return 'Vine'
    case 414: return 'Vile'
    case 415: return 'Vale'
    case 416: return 'Valley'
    case 417: return 'Ville'
    case 418: return 'Valient'
    case 419: return 'Vow'
    case 420: return 'War'
    case 421: return 'Work'
    case 422: return 'White'
    case 423: return 'West'
    case 424: return 'Wind'
    case 425: return 'Walnut'
    case 426: return 'Wheat'
    case 427: return 'Wet'
    case 428: return 'Weasel'
    case 429: return 'Wild'
    case 430: return 'Worm(s)'
    case 431: return 'Wagon'
    case 432: return 'Win'
    case 433: return 'Wolf'
    case 434: return 'Wine'
    case 435: return 'Well'
    case 436: return 'Winter'
    case 437: return 'Wey'
    case 438: return 'Wood'
    case 439: return 'Wool'
    case 440: return 'Wise'
    case 441: return 'Wick'
    case 442: return 'Worthy'
    case 443: return 'Wonder'
    case 444: return 'Warrant'
    case 445: return 'Waddle'
    case 446: return 'Were'
    case 447: return 'Wand'
    case 448: return 'Weep'
    case 449: return 'Watch'
    case 450: return 'Wax'
    case 451: return 'Wayfair'
    case 452: return 'Wayside'
    case 453: return 'Wayward'
    case 454: return 'Weasel'
    case 455: return 'Wizard'
    case 456: return 'Wedge'
    case 457: return 'Well'
    case 458: return 'Wheat'
    case 459: return 'Yard'
    case 460: return 'Zee'


def TownSuffix (suffnum):
  match suffnum:
    case 1: return 'ark'
    case 2: return 'axe'
    case 3: return 'arbor'
    case 4: return 'air'
    case 5: return 'arches'
    case 6: return 'abyss'
    case 7: return 'apostle'
    case 8: return 'ape'
    case 9: return 'argo'
    case 10: return 'asp'
    case 11: return 'anger'
    case 12: return 'alum'
    case 13: return 'ague'
    case 14: return 'age'
    case 15: return 'act'
    case 16: return 'ache'
    case 17: return 'agon'
    case 18: return 'aid'
    case 19: return 'agree'
    case 20: return 'able'
    case 21: return 'ace'
    case 22: return 'ate'
    case 23: return 'basher'
    case 24: return 'breeder'
    case 25: return 'breath'
    case 26: return 'bad'
    case 27: return 'boy'
    case 28: return 'bole'
    case 29: return 'bas'
    case 30: return 'brace'
    case 31: return 'body'
    case 32: return 'birth'
    case 33: return 'bill'
    case 34: return 'but'
    case 35: return 'burst'
    case 36: return 'bridge'
    case 37: return 'bay'
    case 38: return 'ball'
    case 39: return 'bridge'
    case 40: return 'able'
    case 41: return 'bray'
    case 42: return 'balky'
    case 43: return 'beam'
    case 44: return 'balance'
    case 45: return 'bull'
    case 46: return 'bait'
    case 47: return 'boa'
    case 48: return 'berg'
    case 49: return 'band'
    case 50: return 'burrow'
    case 51: return 'bear'
    case 52: return 'branch'
    case 53: return 'bar'
    case 54: return 'burgh'
    case 55: return 'borne'
    case 56: return 'bury'
    case 57: return 'brook'
    case 58: return 'beach'
    case 59: return 'bush'
    case 60: return 'bend'
    case 61: return 'berry'
    case 62: return 'bluff'
    case 63: return 'bank'
    case 64: return 'bit'
    case 65: return 'beck'
    case 66: return 'brush'
    case 67: return 'brown'
    case 68: return 'black'
    case 69: return 'borough'
    case 70: return 'bere'
    case 71: return 'blue'
    case 72: return 'cote'
    case 73: return 'crave'
    case 74: return 'cave'
    case 75: return 'castle'
    case 76: return 'cham'
    case 77: return 'creek'
    case 78: return 'crossing'
    case 79: return 'center'
    case 80: return 'bold'
    case 81: return 'clearing'
    case 82: return 'circle'
    case 83: return 'cock'
    case 84: return 'cat'
    case 85: return 'chase'
    case 86: return 'climb'
    case 87: return 'cluster'
    case 88: return 'cloth'
    case 89: return 'cite'
    case 90: return 'cene'
    case 91: return 'clone'
    case 92: return 'clime'
    case 93: return 'cent'
    case 94: return 'curtain'
    case 95: return 'crew'
    case 96: return 'craft'
    case 97: return 'claim'
    case 98: return 'cate'
    case 99: return 'chin'
    case 100: return 'coot'
    case 101: return 'crown'
    case 102: return 'chain'
    case 103: return 'comber'
    case 104: return 'cherry'
    case 105: return 'cap'
    case 106: return 'canyon'
    case 107: return 'colony'
    case 108: return 'cargo'
    case 109: return 'comic'
    case 110: return 'commune'
    case 111: return 'convent'
    case 112: return 'cone'
    case 113: return 'cooler'
    case 114: return 'coral'
    case 115: return 'council'
    case 116: return 'counter'
    case 117: return 'cover'
    case 118: return 'court'
    case 119: return 'cradle'
    case 120: return 'cox'
    case 121: return 'coyote'
    case 122: return 'crawl'
    case 123: return 'crest'
    case 124: return 'creature'
    case 125: return 'crook'
    case 126: return 'core'
    case 127: return 'crunch'
    case 128: return 'crust'
    case 129: return 'cud'
    case 130: return 'curl'
    case 131: return 'curr'
    case 132: return 'current'
    case 133: return 'cut'
    case 134: return 'curse'
    case 135: return 'cyclone'
    case 136: return 'cad'
    case 137: return 'cypress'
    case 138: return 'den'
    case 139: return 'don'
    case 140: return 'down'
    case 141: return 'dingle'
    case 142: return 'ding'
    case 143: return 'dale'
    case 144: return 'ditch'
    case 145: return 'dog'
    case 146: return 'dell'
    case 147: return 'dike'
    case 148: return 'drudge'
    case 149: return 'dwarf'
    case 150: return 'dock'
    case 151: return 'dis'
    case 152: return 'dip'
    case 153: return 'diamond'
    case 154: return 'dawn'
    case 155: return 'doom'
    case 156: return 'dross'
    case 157: return 'drew'
    case 158: return 'drite'
    case 159: return 'duct'
    case 160: return 'dried'
    case 161: return 'dome'
    case 162: return 'dum'
    case 163: return 'dry'
    case 164: return 'dorf'
    case 165: return 'dont'
    case 166: return 'dust'
    case 167: return 'dile'
    case 168: return 'deck'
    case 169: return 'drop'
    case 170: return 'dasher'
    case 171: return 'daze'
    case 172: return 'dice'
    case 173: return 'deci'
    case 174: return 'deco'
    case 175: return 'def'
    case 176: return 'delight'
    case 177: return 'deity'
    case 178: return 'desire'
    case 179: return 'demand'
    case 180: return 'demon'
    case 181: return 'dent'
    case 182: return 'devil'
    case 183: return 'eel'
    case 184: return 'en'
    case 185: return 'earth'
    case 186: return 'elk'
    case 187: return 'eyed'
    case 188: return 'ebb'
    case 189: return 'echo'
    case 190: return 'eden'
    case 191: return 'edge'
    case 192: return 'egg'
    case 193: return 'emblem'
    case 194: return 'emu'
    case 195: return 'eater'
    case 196: return 'epic'
    case 197: return 'estate'
    case 198: return 'ford'
    case 199: return 'folk'
    case 200: return 'field(s)'
    case 201: return 'fish'
    case 202: return 'flower'
    case 203: return 'fall(s)'
    case 204: return 'foot'
    case 205: return 'firth'
    case 206: return 'fort'
    case 207: return 'foil'
    case 208: return 'fail'
    case 209: return 'frame'
    case 210: return 'flow'
    case 211: return 'fast'
    case 212: return 'form'
    case 213: return 'forrest'
    case 214: return 'fire'
    case 215: return 'force'
    case 216: return 'fin'
    case 217: return 'foul'
    case 218: return 'fowl'
    case 219: return 'friend'
    case 220: return 'fod'
    case 221: return 'fuddle'
    case 222: return 'flag'
    case 223: return 'fellow'
    case 224: return 'fry'
    case 225: return 'fox'
    case 226: return 'fair'
    case 227: return 'fight'
    case 228: return 'ground'
    case 229: return 'gram'
    case 230: return 'glow'
    case 231: return 'gy'
    case 232: return 'grow'
    case 233: return 'gory'
    case 234: return 'guess'
    case 235: return 'glass'
    case 236: return 'gape'
    case 237: return 'gar'
    case 238: return 'gate'
    case 239: return 'grade'
    case 240: return 'gando'
    case 241: return 'gain'
    case 242: return 'grail'
    case 243: return 'grove'
    case 244: return 'grave(s)'
    case 245: return 'glen'
    case 246: return 'grey'
    case 247: return 'green'
    case 248: return 'greave'
    case 249: return 'garth'
    case 250: return 'guard'
    case 251: return 'holt'
    case 252: return 'hour'
    case 253: return 'heat'
    case 254: return 'heap'
    case 255: return 'harp'
    case 256: return 'hot'
    case 257: return 'hive'
    case 258: return 'hovel'
    case 259: return 'hitch'
    case 260: return 'hole'
    case 261: return 'hound'
    case 262: return 'heart'
    case 263: return 'heath'
    case 264: return 'halt'
    case 265: return 'haven'
    case 266: return 'head'
    case 267: return 'hill(s)'
    case 268: return 'house'
    case 269: return 'hollow'
    case 270: return 'hen'
    case 271: return 'hook'
    case 272: return 'heights'
    case 273: return 'harbor'
    case 274: return 'hart'
    case 275: return 'hurst'
    case 276: return 'hand'
    case 277: return 'helm'
    case 278: return 'holm'
    case 279: return 'ham'
    case 280: return 'horn'
    case 281: return 'hall'
    case 282: return 'hold'
    case 283: return 'hedge'
    case 284: return 'hilt'
    case 285: return 'ington'
    case 286: return 'inn'
    case 287: return 'inlet'
    case 288: return 'image'
    case 289: return 'ilk'
    case 290: return 'imp'
    case 291: return 'ice'
    case 292: return 'idol'
    case 293: return 'idyll'
    case 294: return 'ill'
    case 295: return 'imprint'
    case 296: return 'Indian'
    case 297: return 'insect'
    case 298: return 'iron'
    case 299: return 'ivory'
    case 300: return 'ivy'
    case 301: return 'just'
    case 302: return 'jure'
    case 303: return 'journ'
    case 304: return 'junct'
    case 305: return 'jam'
    case 306: return 'join'
    case 307: return 'jackal'
    case 308: return 'jaguar'
    case 309: return 'jade'
    case 310: return 'jamb'
    case 311: return 'jar'
    case 312: return 'jaw'
    case 313: return 'jig'
    case 314: return 'job'
    case 315: return 'joy'
    case 316: return 'jay'
    case 317: return 'jowl'
    case 318: return 'joust'
    case 319: return 'judge'
    case 320: return 'jug'
    case 321: return 'jump'
    case 322: return 'kang'
    case 323: return 'kan'
    case 324: return 'karst'
    case 325: return 'ken'
    case 326: return 'kennel'
    case 327: return 'key'
    case 328: return 'kettle'
    case 329: return 'kill'
    case 330: return 'kindred'
    case 331: return 'kindle'
    case 332: return 'king'
    case 333: return 'klein'
    case 334: return 'knife'
    case 335: return 'knock'
    case 336: return 'knight'
    case 337: return 'knot'
    case 338: return 'knuckle'
    case 339: return 'know'
    case 340: return 'krone'
    case 341: return 'kid'
    case 342: return 'keep'
    case 343: return 'kame'
    case 344: return 'keel'
    case 345: return 'knoll'
    case 346: return 'lan'
    case 347: return 'lin'
    case 348: return 'lon'
    case 349: return 'lake'
    case 350: return 'land'
    case 351: return 'lock'
    case 352: return 'low'
    case 353: return 'leigh'
    case 354: return 'leg'
    case 355: return 'lair'
    case 356: return 'lark'
    case 357: return 'larva'
    case 358: return 'leech'
    case 359: return 'loose'
    case 360: return 'leper'
    case 361: return 'load'
    case 362: return 'levy'
    case 363: return 'leaf'
    case 364: return 'lecher'
    case 365: return 'lead'
    case 366: return 'laugh'
    case 367: return 'latch'
    case 368: return 'las'
    case 369: return 'like'
    case 370: return 'lure'
    case 371: return 'lack'
    case 372: return 'lord'
    case 373: return 'late'
    case 374: return 'law'
    case 375: return 'line'
    case 376: return 'lar'
    case 377: return 'life'
    case 378: return 'lift'
    case 379: return 'lene'
    case 380: return 'lis'
    case 381: return 'lane'
    case 382: return 'lund'
    case 383: return 'lore'
    case 384: return 'lade'
    case 385: return 'lick'
    case 386: return 'link'
    case 387: return 'loon'
    case 388: return 'labor'
    case 389: return 'lady'
    case 390: return 'ladd'
    case 391: return 'lamp'
    case 392: return 'lang'
    case 393: return 'lantern'
    case 394: return 'mart'
    case 395: return 'market'
    case 396: return 'mere'
    case 397: return 'mel'
    case 398: return 'mouth'
    case 399: return 'moor'
    case 400: return 'mill'
    case 401: return 'mead'
    case 402: return 'man'
    case 403: return 'more'
    case 404: return 'mont'
    case 405: return 'mound'
    case 406: return 'mark'
    case 407: return 'march'
    case 408: return 'mine'
    case 409: return 'mist'
    case 410: return 'music'
    case 411: return 'mate'
    case 412: return 'ment'
    case 413: return 'meter'
    case 414: return 'mass'
    case 415: return 'made'
    case 416: return 'mode'
    case 417: return 'math'
    case 418: return 'mend'
    case 419: return 'mat'
    case 420: return 'milk'
    case 421: return 'mirth'
    case 422: return 'muck'
    case 423: return 'moose'
    case 424: return 'miss'
    case 425: return 'none'
    case 426: return 'nose'
    case 427: return 'narrows'
    case 428: return 'name'
    case 429: return 'nail'
    case 430: return 'nat'
    case 431: return 'naught'
    case 432: return 'neat'
    case 433: return 'nectar'
    case 434: return 'needle'
    case 435: return 'neigh'
    case 436: return 'news'
    case 437: return 'nibble'
    case 438: return 'night'
    case 439: return 'niche'
    case 440: return 'nickle'
    case 441: return 'nil'
    case 442: return 'noise'
    case 443: return 'noble'
    case 444: return 'nock'
    case 445: return 'net'
    case 446: return 'neck'
    case 447: return 'nob'
    case 448: return 'ness'
    case 449: return 'nymph'
    case 450: return 'over'
    case 451: return 'oil'
    case 452: return 'orb'
    case 453: return 'org'
    case 454: return 'other'
    case 455: return 'ogy'
    case 456: return 'one'
    case 457: return 'off'
    case 458: return 'open'
    case 459: return 'ooze'
    case 460: return 'oak'
    case 461: return 'oar'
    case 462: return 'obelisk'
    case 463: return 'oce'
    case 464: return 'ocher'
    case 465: return 'ode'
    case 466: return 'odor'
    case 467: return 'omen'
    case 468: return 'oposs'
    case 469: return 'oracle'
    case 470: return 'order'
    case 471: return 'orig'
    case 472: return 'orient'
    case 473: return 'out'
    case 474: return 'owl'
    case 475: return 'orchard'
    case 476: return 'python'
    case 477: return 'pixie'
    case 478: return 'puddle'
    case 479: return 'perch'
    case 480: return 'pod'
    case 481: return 'pura'
    case 482: return 'pile'
    case 483: return 'pha'
    case 484: return 'pitch'
    case 485: return 'port'
    case 486: return 'pock'
    case 487: return 'pick'
    case 488: return 'pedal'
    case 489: return 'power'
    case 490: return 'post'
    case 491: return 'pot'
    case 492: return 'polk'
    case 493: return 'pass'
    case 494: return 'praise'
    case 495: return 'pace'
    case 496: return 'pad'
    case 497: return 'pall'
    case 498: return 'palm'
    case 499: return 'pan'
    case 500: return 'par'
    case 501: return 'patrol'
    case 502: return 'pat'
    case 503: return 'pearl'
    case 504: return 'peacock'
    case 505: return 'pool'
    case 506: return 'pit'
    case 507: return 'pond'
    case 508: return 'path'
    case 509: return 'park'
    case 510: return 'point'
    case 511: return 'place'
    case 512: return 'plains'
    case 513: return 'pike'
    case 514: return 'patch'
    case 515: return 'peak'
    case 516: return 'pass'
    case 517: return 'pier'
    case 518: return 'pack'
    case 519: return 'pair'
    case 520: return 'pause'
    case 521: return 'pol'
    case 522: return 'quin'
    case 523: return 'que'
    case 524: return 'quad'
    case 525: return 'quack'
    case 526: return 'quake'
    case 527: return 'quail'
    case 528: return 'qualms'
    case 529: return 'quartz'
    case 530: return 'queen'
    case 531: return 'quick'
    case 532: return 'quarry'
    case 533: return 'quest'
    case 534: return 'quay'
    case 535: return 'rew'
    case 536: return 'rose'
    case 537: return 'red'
    case 538: return 'rack'
    case 539: return 'rook'
    case 540: return 'ring'
    case 541: return 'rest'
    case 542: return 'ridge'
    case 543: return 'rill(s)'
    case 544: return 'rapids'
    case 545: return 'ral'
    case 546: return 'root'
    case 547: return 'right'
    case 548: return 'rach'
    case 549: return 'ram'
    case 550: return 'rone'
    case 551: return 'rine'
    case 552: return 'ron'
    case 553: return 'round'
    case 554: return 'rite'
    case 555: return 'rett'
    case 556: return 'rain'
    case 557: return 'ruin'
    case 558: return 'roll'
    case 559: return 'ranger'
    case 560: return 'ramp'
    case 561: return 'roar'
    case 562: return 'rep'
    case 563: return 'race'
    case 564: return 'rabble'
    case 565: return 'raft'
    case 566: return 'rail'
    case 567: return 'rank'
    case 568: return 'rec'
    case 569: return 'rod'
    case 570: return 'realm'
    case 571: return 'rash'
    case 572: return 'road'
    case 573: return 'robe'
    case 574: return 'roof'
    case 575: return 'room'
    case 576: return 'roost'
    case 577: return 'reef'
    case 578: return 'scale'
    case 579: return 'side'
    case 580: return 'scar'
    case 581: return 'skill'
    case 582: return 'shoe'
    case 583: return 'strip'
    case 584: return 'sley'
    case 585: return 'stad'
    case 586: return 'sod'
    case 587: return 'stone'
    case 588: return 'sby'
    case 589: return 'say'
    case 590: return 'shield'
    case 591: return 'springs'
    case 592: return 'shine'
    case 593: return 'shire'
    case 594: return 'stable'
    case 595: return 'stream'
    case 596: return 'set'
    case 597: return 'sea'
    case 598: return 'sound'
    case 599: return 'stead'
    case 600: return 'shore'
    case 601: return 'son'
    case 602: return 'sett'
    case 603: return 'shade'
    case 604: return 'stock'
    case 605: return 'sword'
    case 606: return 'seed'
    case 607: return 'straight(s)'
    case 608: return 'square'
    case 609: return 'shroud'
    case 610: return 'sher'
    case 611: return 'steed'
    case 612: return 'sting'
    case 613: return 'soon'
    case 614: return 'sun'
    case 615: return 'storm'
    case 616: return 'sur'
    case 617: return 'slant'
    case 618: return 'scope'
    case 619: return 'site'
    case 620: return 'scape'
    case 621: return 'scent'
    case 622: return 'sin'
    case 623: return 'stral'
    case 624: return 'stray'
    case 625: return 'sphere'
    case 626: return 'shaft'
    case 627: return 'ship'
    case 628: return 'space'
    case 629: return 'stork'
    case 630: return 'sand'
    case 631: return 'stand'
    case 632: return 'scream'
    case 633: return 'strike'
    case 634: return 'swing'
    case 635: return 'stage'
    case 636: return 'skull'
    case 637: return 'size'
    case 638: return 'scar'
    case 639: return 'star'
    case 640: return 'stalk'
    case 641: return 'seige'
    case 642: return 'strut'
    case 643: return 'scribe'
    case 644: return 'swamp'
    case 645: return 'town'
    case 646: return 'ton'
    case 647: return 'tree'
    case 648: return 'tower'
    case 649: return 'thorn'
    case 650: return 'tale'
    case 651: return 'tan'
    case 652: return 'talk'
    case 653: return 'tic'
    case 654: return 'trick'
    case 655: return 'tight'
    case 656: return 'time'
    case 657: return 'tee'
    case 658: return 'tone'
    case 659: return 'trope'
    case 660: return 'tint'
    case 661: return 'trust'
    case 662: return 'tory'
    case 663: return 'torch'
    case 664: return 'try'
    case 665: return 'tringe'
    case 666: return 'tracks'
    case 667: return 'telle'
    case 668: return 'trade'
    case 669: return 'tender'
    case 670: return 'think'
    case 671: return 'token'
    case 672: return 'tide'
    case 673: return 'tray'
    case 674: return 'trat'
    case 675: return 'up'
    case 676: return 'user'
    case 677: return 'union'
    case 678: return 'usher'
    case 679: return 'urn'
    case 680: return 'vin'
    case 681: return 'vent'
    case 682: return 'ver'
    case 683: return 'vert'
    case 684: return 'vol'
    case 685: return 'vat'
    case 686: return 'vast'
    case 687: return 'vaga'
    case 688: return 'valu'
    case 689: return 'valon'
    case 690: return 'vanish'
    case 691: return 'vault'
    case 692: return 'vermin'
    case 693: return 'victor'
    case 694: return 'vineyard'
    case 695: return 'vic'
    case 696: return 'vision'
    case 697: return 'voice'
    case 698: return 'vult'
    case 699: return 'void'
    case 700: return 'vern'
    case 701: return 'ville'
    case 702: return 'von'
    case 703: return 'valley'
    case 704: return 'vista'
    case 705: return 'vale'
    case 706: return 'view'
    case 707: return 'verse'
    case 708: return 'vamp'
    case 709: return 'van'
    case 710: return 'vanda'
    case 711: return 'vanir'
    case 712: return 'vant'
    case 713: return 'vapor'
    case 714: return 'varia'
    case 715: return 'varna'
    case 716: return 'vass'
    case 717: return 'vest'
    case 718: return 'venom'
    case 719: return 'venture'
    case 720: return 'vanity'
    case 721: return 'verdict'
    case 722: return 'verse'
    case 723: return 'vestige'
    case 724: return 'vicar'
    case 725: return 'viceroy'
    case 726: return 'vill'
    case 727: return 'vigil'
    case 728: return 'vigor'
    case 729: return 'villa'
    case 730: return 'village'
    case 731: return 'viper'
    case 732: return 'violet'
    case 733: return 'virtue'
    case 734: return 'virg'
    case 735: return 'white'
    case 736: return 'well'
    case 737: return 'wolf'
    case 738: return 'wyvern'
    case 739: return 'world'
    case 740: return 'wing'
    case 741: return 'wild'
    case 742: return 'war'
    case 743: return 'worm'
    case 744: return 'wash'
    case 745: return 'ward'
    case 746: return 'watt'
    case 747: return 'wife'
    case 748: return 'way'
    case 749: return 'win'
    case 750: return 'wagon'
    case 751: return 'wail'
    case 752: return 'wort'
    case 753: return 'widow'
    case 754: return 'weevil'
    case 755: return 'woman'
    case 756: return 'weed'
    case 757: return 'wish'
    case 758: return 'wisper'
    case 759: return 'whip'
    case 760: return 'whole'
    case 761: return 'witch'
    case 762: return 'watch'
    case 763: return 'wick'
    case 764: return 'wood'
    case 765: return 'worth'
    case 766: return 'wistle'
    case 767: return 'wool'
    case 768: return 'walk'
    case 769: return 'water'
    case 770: return 'ware'
    case 771: return 'well'
    case 772: return 'wright'
    case 773: return 'wall'
    case 774: return 'years'
    case 775: return 'yean'
    case 776: return 'youth'
    case 777: return 'yond'
    case 778: return 'yan'
    case 779: return 'yas'
    case 780: return 'yaw'
    case 781: return 'yank'
    case 782: return 'yawn'
    case 783: return 'yeoman'
    case 784: return 'yoke'
    case 785: return 'yore'
    case 786: return 'yard'
    case 787: return 'york'
    case 788: return 'yack'
    case 789: return 'zan'
    case 790: return 'zoan'
    case 791: return 'zone'
    case 792: return 'zoa'
    case 793: return 'zine'
    case 794: return 'zote'
    case 795: return 'zel'
    case 796: return 'zoic'
    case 797: return 'zole'
    case 798: return 'zod'
    case 799: return 'zeal'
    case 800: return 'zest'

def GovTypeHam (GovTypeHamNum) :
   match GovTypeHamNum:
       case GovTypeHamNum if 1 <= GovTypeHamNum <= 50:
           return 'No Government'
       case GovTypeHamNum if 51 <= GovTypeHamNum <= 80:
           return 'Agrarian/Tribal (GM Choice)'
       case GovTypeHamNum if 81 <= GovTypeHamNum <= 100:
           return 'Religious'

def GovWorksHam (GovWorksHamNum) :
    match GovWorksHamNum:
        case GovWorksHamNum if 1 <= GovWorksHamNum <= 2:
            return 'Town Square'
        case GovWorksHamNum if 3 <= GovWorksHamNum <= 4:
            return 'Meeting Hall'      
        case GovWorksHamNum if 5 <= GovWorksHamNum <= 6:
            return 'Tax Office'
        case GovWorksHamNum if 7 <= GovWorksHamNum <= 8:
            return 'Grainery/Warehouse'
        case GovWorksHamNum if 9 <= GovWorksHamNum <= 10:
            return 'Militia HQ/Jail'
        case GovWorksHamNum if 11 <= GovWorksHamNum <= 12:
            return 'Leadership Home'
        case GovWorksHamNum if 13 <= GovWorksHamNum <= 14:
            return 'Lookout Tower/Guardhouse'


def MerchQuality (qualnum):
   match qualnum:
       case qualnum if 1 <= qualnum <= 5:
           return 'Shoddy'
       case qualnum if 6 <= qualnum <= 11:
           return 'Poor'
       case qualnum if 12 <= qualnum <= 16:
           return 'Poor but appears fair'
       case qualnum if 17 <= qualnum <= 20:
           return 'Poor but appears good'
       case qualnum if 21 <= qualnum <= 50:
           return 'Fair'
       case qualnum if 51 <= qualnum <= 80:
           return 'Good'
       case qualnum if 81 <= qualnum <= 90:
           return 'Very good'
       case qualnum if 91 <= qualnum <= 96:
           return 'Excellent'
       case qualnum if 97 <= qualnum <= 100:
           return 'Superior workmanship'

def MerchDisposition (qualdispnum):
   match qualdispnum:
       case qualdispnum if 1 <= qualdispnum <= 10:
           return 'Sour/Gruff'
       case qualdispnum if 11 <= qualdispnum <= 20:
           return 'Quiet and reserved'
       case qualdispnum if 21 <= qualdispnum <= 30:
           return 'Boisterous'
       case qualdispnum if 31 <= qualdispnum <= 40:
           return 'Pushy/Aggressive'
       case qualdispnum if 41 <= qualdispnum <= 60:
           return 'Friendly'
       case qualdispnum if 61 <= qualdispnum <= 80:
           return 'Courteous'
       case qualdispnum if 81 <= qualdispnum <= 90:
           return 'Talkative'
       case qualdispnum if 91 <= qualdispnum <= 96:
           return 'Suspicious/Distrusting'
       case qualdispnum if 97 <= qualdispnum <= 100:
           return 'Shifty/Dishonest'

def MerchMotivation (motdispnum):
   match motdispnum:
       case motdispnum if 1 <= motdispnum <= 10:
           return 'Greed'
       case motdispnum if 11 <= motdispnum <= 20:
           return 'Support a Family'
       case motdispnum if 21 <= motdispnum <= 30:
           return 'Pride in Work'
       case motdispnum if 31 <= motdispnum <= 40:
           return 'Striving for quality'
       case motdispnum if 41 <= motdispnum <= 60:
           return 'Striving for quantity'
       case motdispnum if 61 <= motdispnum <= 80:
           return 'To support themselves'
       case motdispnum if 81 <= motdispnum <= 90:
           return 'Hobby - something to do'
       case motdispnum if 91 <= motdispnum <= 96:
           return 'Enjoyment - likes to work'
       case motdispnum if 97 <= motdispnum <= 100:
           return 'Service - likes to help others'

# subroutine to describe the shop and its owner

def DescribeShop():
    busid = random.randint(1,100)
    print ('Business Type: ' + BusinessType(busid))
    merchqualid = random.randint(1,100)
    print ('   Merchant Quality: ' + MerchQuality(merchqualid))
    merchdispid = random.randint(1,100);
    print ('   Merchant Disposition: ' + MerchDisposition (merchdispid))
    merchmotid = random.randint(1,100);
    print ('   Merchant Motivation: ' + MerchMotivation (merchmotid))
    if 0 <= rannum <= 2:
        OwnerRacetxt = OwnerRaceVillage (random.randint(1,100))
        print ('   Owner Race: ' + OwnerRacetxt)
    if 3 <= rannum <= 5:
        OwnerTownRacetxt = OwnerRaceTown (random.randint(1,100))
        print ('   Owner Race: ' + OwnerTownRacetxt)
    if 6 <= rannum <= 7:
        OwnerCityRacetxt = OwnerRaceCity (random.randint(1,100))
        print ('   Owner Race: ' + OwnerCityRacetxt)

# Patron Motivations

def get_patron_motivation(patmotnum):
    match patmotnum:
        case patmotnum if 1 <= patmotnum <= 5:
            return ('Wealth & Tribute – Wants steady payments, rare treasures, or hoarded riches.')
        case patmotnum if 6 <= patmotnum <= 10:
            return ('Influence & Power – Seeks political leverage, dominion, or loyalty.')
        case patmotnum if 11 <= patmotnum <= 15:
            return ('Revenge – Patron is obsessed with vengeance against an enemy.')
        case patmotnum if 16 <= patmotnum <= 20:
            return ('Knowledge & Secrets – Wants forbidden lore, lost magic, or ancient truths.')
        case patmotnum if 21 <= patmotnum <= 25:
            return ('Religious Duty – Enforces faith, conversion, or eradication of heresy.')
        case patmotnum if 26 <= patmotnum <= 30:
            return ('Corruption/Temptation – Seeks to test, corrupt, or morally compromise mortals.')
        case patmotnum if 31 <= patmotnum <= 35:
            return ('Restoration – Wishes to reclaim lost lands, rebuild ruins, or restore status.')
        case patmotnum if 36 <= patmotnum <= 40:
            return ('Protection – Desires to shield a community, bloodline, or territory.')
        case patmotnum if 41 <= patmotnum <= 45:
            return ('Chaos/Mischief – Wants to cause disorder, trick others, or destabilize order.')
        case patmotnum if 46 <= patmotnum <= 50:
            return ('Experimentation – Uses the PCs as test subjects for spells, alchemy, or schemes.')
        case patmotnum if 51 <= patmotnum <= 55:
            return ('Legacy – Wants their name, family, or order remembered forever.')
        case patmotnum if 46 <= patmotnum <= 50:
            return ('Experimentation – Uses the PCs as test subjects for spells, alchemy, or schemes.')
        case patmotnum if 51 <= patmotnum <= 55:
            return ('Legacy – Wants their name, family, or order remembered forever.')
        case patmotnum if 56 <= patmotnum <= 60:
            return ('Balance – Seeks to preserve natural, cosmic, or political equilibrium.')
        case patmotnum if 61 <= patmotnum <= 65:
            return ('Expansion – Patron desires new lands, converts, or loyal followers.')
        case patmotnum if 66 <= patmotnum <= 70:
            return ('War – Focused on conquest, military campaigns, or endless conflict.')
        case patmotnum if 71 <= patmotnum <= 75:
            return ('Domination – Desires control of minds, nations, or entire planes.')
        case patmotnum if 76 <= patmotnum <= 82:
            return ('Survival – Patron is endangered and needs protection or secrecy.')
        case patmotnum if 83 <= patmotnum <= 90:
            return ('Obsession – Fixated on one person, place, object, or prophecy.')
        case patmotnum if 91 <= patmotnum <= 93:
            return ('Testing Worth – Patron wants to measure strength, loyalty, or destiny of PCs.')
        case patmotnum if 94 <= patmotnum <= 97:
            return ('Love/Attachment – Genuine (or twisted) affection for a person/object (possibly including PCs).')
        case patmotnum if 98 <= patmotnum <= 100:
            return ('Mystery – Patron’s true motives remain unknown—even to themselves (DM Choice).')

 


# Patron Subroutine
def DescribePatron():
    if 0 <= rannum <= 2:
        OwnerRacetxt = OwnerRaceVillage (random.randint(1,100))
        print ('   Patron Race: ' + OwnerRacetxt)
        print ('   Patron Motivation: ' + get_patron_motivation(random.randint(1,100)))
        print ('   Patron Profession: ' + get_patron_profession(random.randint(1,114)))
    if 3 <= rannum <= 5:
        OwnerTownRacetxt = OwnerRaceTown (random.randint(1,100))
        print ('   Patron Race: ' + OwnerTownRacetxt)
        print ('   Patron Motivation: ' + get_patron_motivation(random.randint(1,100)))
        print ('   Patron Profession: ' + get_patron_profession(random.randint(1,114)))
    if 6 <= rannum <= 7:
        OwnerCityRacetxt = OwnerRaceCity (random.randint(1,100))
        print ('   Patron Race: ' + OwnerCityRacetxt)
        print ('   Patron Motivation: ' + get_patron_motivation(random.randint(1,100)))
        print ('   Patron Profession: ' + get_patron_profession(random.randint(1,114)))




# main routine   
Wm = "Random Business Generator\nVersion 1\nAuthor: James Johannesson"
print(Wm)
print ('Do you want to generate a random town or specific type:')
print ('0 - Hamlet (Pop 50-250)')
print ('1 - Village (Pop 200-500')
print ('2 - Village - Large (Pop 500-1000)')
print ('3 - Town - Small (Pop 500-2000)')
print ('4 - Town - Medium (Pop 2000-5000)')
print ('5 - Town - Large (Pop 5000-10000)')
print ('6 - City - Small (Pop 10000-20000)')
print ('7 - City - Large (Pop 15000-30000)')
inputnumber = int(input('Enter a number above or 8 for a random generation? '))

if inputnumber == 8: 
   rannum = random.randint(0,7)
else:
   rannum = inputnumber

print ("Community Type: " + Community(rannum))
popnumber = Population(rannum)
print ("Population: " + str(popnumber))

if rannum == 0:
     GovTypeHamTxt = GovTypeHam(random.randint(1,100))
     print ('Government Type: ' + GovTypeHamTxt)


shopnumber = ShopOwners(rannum)
print ("Number of Merchants and Shop Owners: " + str(shopnumber))
WallTypeText = WallType(rannum)
print ('   Wall Type: ' + WallTypeText)
print ('   Wall Characteristics: ' + WallChar(random.randint(1,20)))
print ('   Wall Defenses: ' + WallChar (random.randint(1,20)))

#Random Name Generation

print ('\nEntering Random Name Generator')
for i in range (5):
    prefexran = random.randint(1,460)
    suffixran = random.randint(1,800)
    prefixtxt = TownPrefix(prefexran)
    suffixtxt = TownSuffix(suffixran)
    print ('Possible Name ' + str(i+1) + ' ' + prefixtxt + suffixtxt)  

# Religion Section

print ('\nTemples within Community:')

if rannum == 0 and GovTypeHamTxt == 'Religious':
   TempleHamTxt = TempleVillage (11)  # pass 11 to the function to hard code 1 temple for a religous government
   print (TempleHamTxt)
   
if rannum == 0 and GovTypeHamTxt != 'Religious':
    TempleVillTxt = TempleVillage (random.randint(1,20))
    print (TempleVillTxt)

if 1 <= rannum <= 2:
    TempleVillTxt = TempleVillage (random.randint(1,20))
    print (TempleVillTxt)

if 3 <= rannum <= 5:
    TempleTownTxt = TempleTown (random.randint(1,20))
    print (TempleTownTxt)

if 6 <= rannum <= 7:
    TempleCityTxt = TempleCity (random.randint(1,20))
    print (TempleCityTxt)

# Government Works


if rannum == 0 and GovTypeHamTxt == 'Religious':
    print ('\nGovernment Works (If duplicates make it larger or GM choice)')
    print ('Temple')

if rannum == 0 and GovTypeHamTxt == 'Agrarian/Tribal (GM Choice)':   
   print ('\nGovernment Works (If duplicates make it larger or GM choice)')
   HamWorksNum = random.randint(1,2)
   if HamWorksNum == 1:
        HamWorksTxt = GovWorksHam (random.randint(1,14))
        print (HamWorksTxt)
   else:
        HamWorksTxt = GovWorksHam (random.randint(1,14))
        print (HamWorksTxt)
        HamWorksTxt = GovWorksHam (random.randint(1,14))
        print (HamWorksTxt)

    

#Business Listing

print ('\nBusiness Listing')
shopnumber = ShopOwners(rannum)
print ("Number of Merchants and Shop Owners: " + str(shopnumber))
if shopnumber == 0:
    print ('No Shops in Hamlet - Adventurers must ask townfolk for lodging')
    shopcount = shopnumber
else:
    # All towns that have a tavern
    shopcount = shopnumber
    print ('Business Type: Tavern')
    merchqualid = random.randint(1,100)
    print ('   Merchant Quality: ' + MerchQuality(merchqualid))
    merchdispid = random.randint(1,100)
    print ('   Merchant Disposition: ' + MerchDisposition (merchdispid))
    merchmotid = random.randint(1,100)
    print ('   Merchant Motivation: ' + MerchMotivation (merchmotid))
    Tavernid = random.randint(1,100)
    print ('   Tavern Owner Race: ' + TavernOwner(Tavernid))    
    shopcount -= 1

if 0 < shopcount <= 5:
    # If there are more less than 5 shops after a tavern they also have an inn
    print ('Note: If an Inn is not listed randomly the tavern will have beds for rent')
    while shopcount > 0:
        busid = random.randint(1,100)
        DescribeShop()
        shopcount -= 1      
        
if shopcount >= 6:
    # If more than 6 merchants one will be an inn
    print ('Business Type: Inn') 
    merchqualid = random.randint(1,100)
    print ('   Merchant Quality: ' + MerchQuality(merchqualid))
    merchdispid = random.randint(1,100)
    print ('   Merchant Disposition: ' + MerchDisposition (merchdispid))
    merchmotid = random.randint(1,100)
    print ('   Merchant Motivation: ' + MerchMotivation (merchmotid))
    Tavernid = random.randint(1,100)
    print ('   Inn Owner Race: ' + TavernOwner(Tavernid))        
    shopcount -= 1
    while shopcount > 0:
        busid = random.randint(1,100)
        DescribeShop()
        shopcount -= 1        
        
        
# Patron Listing

if rannum == 0:  #Hamlet Patrons
    randpatrons = random.randint(0,1)
    print ('\nNumber of Patrons: ' + str(randpatrons))
    if randpatrons == 1:
        print ('Random Patron Encounter')
        DescribePatron()

if rannum == 1 or rannum == 2:  #Village Patrons
    randpatrons = random.randint(1,2)
    print ('\nNumber of Patrons: ' + str(randpatrons))
    while randpatrons > 0:
        DescribePatron()
        randpatrons -= 1

if rannum == 3 or rannum == 4 or rannum == 5: #Town Patrons
    randpatrons = random.randint(3,5)
    print ('\nNumber of Patrons: ' + str(randpatrons))
    while randpatrons > 0:
        DescribePatron()
        randpatrons -= 1
 
if rannum == 6 or rannum == 7: #City Patrons
    randpatrons = random.randint(4,9)
    print ('\nbNumber of Patrons: ' + str(randpatrons))
    while randpatrons > 0:
        DescribePatron()
        randpatrons -= 1
 
