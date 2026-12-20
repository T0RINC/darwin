# Darwin question bank source. Run: python3 tools/bank_src.py  -> writes bank.json (keeps any "frozen" list already there).
# Answer rows: (name, points, aliases...). Points run from 5 (the obvious) to 95 (the obscure).
import json, pathlib

P = []  # prompts
def q(id, text, themes, *answers):
    P.append({'id': id, 'q': text, 'themes': themes,
              'a': [{'n': a[0], 'p': a[1], 'al': list(a[2:])} for a in answers]})

q('p001', 'Name a living species of great ape.', ['mammals'],
  ('Chimpanzee', 5, 'chimp', 'common chimpanzee', 'Pan troglodytes'),
  ('Western gorilla', 10, 'gorilla', 'western lowland gorilla', 'cross river gorilla', 'Gorilla gorilla'),
  ('Bornean orangutan', 15, 'orangutan', 'orang utan', 'orang-utan', 'Pongo pygmaeus'),
  ('Bonobo', 25, 'pygmy chimpanzee', 'Pan paniscus'),
  ('Eastern gorilla', 35, 'mountain gorilla', 'grauers gorilla', 'eastern lowland gorilla', 'Gorilla beringei'),
  ('Sumatran orangutan', 45, 'Pongo abelii'),
  ('Human', 60, 'humans', 'Homo sapiens', 'people', 'us'),
  ('Tapanuli orangutan', 90, 'Pongo tapanuliensis'))
q('p002', 'Name a living species of penguin.', ['birds'],
  ('Emperor penguin', 5, 'emperor', 'Aptenodytes forsteri'),
  ('King penguin', 10, 'king', 'Aptenodytes patagonicus'),
  ('Adélie penguin', 25, 'adelie', 'Pygoscelis adeliae'),
  ('Gentoo penguin', 25, 'gentoo', 'Pygoscelis papua'),
  ('African penguin', 30, 'jackass penguin', 'black footed penguin', 'cape penguin', 'Spheniscus demersus'),
  ('Chinstrap penguin', 35, 'chinstrap', 'Pygoscelis antarcticus'),
  ('Galápagos penguin', 35, 'galapagos', 'Spheniscus mendiculus'),
  ('Little penguin', 35, 'little blue penguin', 'blue penguin', 'fairy penguin', 'white flippered penguin', 'korora', 'Eudyptula minor'),
  ('Humboldt penguin', 40, 'humboldt', 'peruvian penguin', 'Spheniscus humboldti'),
  ('Magellanic penguin', 40, 'magellanic', 'Spheniscus magellanicus'),
  ('Macaroni penguin', 40, 'macaroni', 'Eudyptes chrysolophus'),
  ('Rockhopper penguin', 45, 'rockhopper', 'southern rockhopper', 'northern rockhopper', 'eastern rockhopper', 'Eudyptes chrysocome', 'Eudyptes moseleyi'),
  ('Yellow-eyed penguin', 65, 'yellow eyed', 'hoiho', 'Megadyptes antipodes'),
  ('Royal penguin', 70, 'Eudyptes schlegeli'),
  ('Fiordland penguin', 75, 'fiordland crested penguin', 'tawaki', 'Eudyptes pachyrhynchus'),
  ('Snares penguin', 85, 'snares crested penguin', 'Eudyptes robustus'),
  ('Erect-crested penguin', 85, 'erect crested', 'Eudyptes sclateri'))
q('p003', 'Name a living species of bear.', ['mammals'],
  ('Brown bear', 5, 'grizzly', 'grizzly bear', 'kodiak bear', 'Ursus arctos'),
  ('Polar bear', 5, 'Ursus maritimus'),
  ('Giant panda', 10, 'panda', 'panda bear', 'Ailuropoda melanoleuca'),
  ('American black bear', 15, 'black bear', 'Ursus americanus'),
  ('Sun bear', 35, 'malayan sun bear', 'Helarctos malayanus'),
  ('Spectacled bear', 40, 'andean bear', 'Tremarctos ornatus'),
  ('Sloth bear', 45, 'Melursus ursinus'),
  ('Asian black bear', 55, 'moon bear', 'asiatic black bear', 'Ursus thibetanus'))
q('p004', 'Name a geological period that ended with one of the “Big Five” mass extinctions.', ['extinction', 'tough-no'],
  ('Cretaceous', 5, 'end cretaceous', 'k pg', 'kt'),
  ('Permian', 15, 'end permian', 'great dying'),
  ('Triassic', 30, 'end triassic'),
  ('Devonian', 45, 'late devonian'),
  ('Ordovician', 55, 'end ordovician'))
q('p005', 'Name a living species of rhinoceros.', ['mammals'],
  ('White rhinoceros', 5, 'white rhino', 'square lipped rhinoceros', 'Ceratotherium simum'),
  ('Black rhinoceros', 10, 'black rhino', 'hook lipped rhinoceros', 'Diceros bicornis'),
  ('Indian rhinoceros', 25, 'indian rhino', 'greater one horned rhinoceros', 'one horned rhino', 'Rhinoceros unicornis'),
  ('Sumatran rhinoceros', 45, 'sumatran rhino', 'hairy rhinoceros', 'Dicerorhinus sumatrensis'),
  ('Javan rhinoceros', 55, 'javan rhino', 'lesser one horned rhinoceros', 'Rhinoceros sondaicus'))
q('p006', 'Name a living species of the big-cat genus Panthera.', ['mammals'],
  ('Lion', 5, 'Panthera leo'), ('Tiger', 5, 'Panthera tigris'),
  ('Leopard', 15, 'panther', 'Panthera pardus'), ('Jaguar', 20, 'Panthera onca'),
  ('Snow leopard', 40, 'ounce', 'Panthera uncia'))
q('p007', 'Name a living monotreme (an egg-laying mammal).', ['mammals', 'evolution'],
  ('Platypus', 5, 'duck billed platypus', 'Ornithorhynchus anatinus'),
  ('Short-beaked echidna', 15, 'echidna', 'spiny anteater', 'Tachyglossus aculeatus'),
  ('Western long-beaked echidna', 60, 'Zaglossus bruijni', 'long beaked echidna'),
  ('Eastern long-beaked echidna', 65, 'Zaglossus bartoni'),
  ('Sir David’s long-beaked echidna', 80, 'attenboroughs echidna', 'attenborough s long beaked echidna', 'sir davids echidna', 'Zaglossus attenboroughi'))
q('p008', 'Name a living species of elephant.', ['mammals'],
  ('African bush elephant', 5, 'african elephant', 'savanna elephant', 'african savanna elephant', 'Loxodonta africana'),
  ('Asian elephant', 10, 'indian elephant', 'Elephas maximus'),
  ('African forest elephant', 35, 'forest elephant', 'Loxodonta cyclotis'))
q('p009', 'Name a living member of the camel family, Camelidae.', ['classification'],
  ('Dromedary', 5, 'arabian camel', 'one humped camel', 'camel', 'Camelus dromedarius'),
  ('Bactrian camel', 10, 'two humped camel', 'Camelus bactrianus'),
  ('Llama', 10, 'Lama glama'), ('Alpaca', 15, 'Vicugna pacos', 'Lama pacos'),
  ('Vicuña', 35, 'vicuna', 'Vicugna vicugna'), ('Guanaco', 40, 'Lama guanicoe'),
  ('Wild Bactrian camel', 70, 'wild camel', 'Camelus ferus'))
q('p010', 'Name a living ratite (the flightless bird group that includes the ostrich).', ['birds'],
  ('Ostrich', 5, 'common ostrich', 'somali ostrich', 'Struthio camelus'),
  ('Emu', 5, 'Dromaius novaehollandiae'),
  ('Southern cassowary', 15, 'cassowary', 'Casuarius casuarius'),
  ('Kiwi', 15, 'brown kiwi', 'spotted kiwi', 'Apteryx'),
  ('Greater rhea', 20, 'rhea', 'american rhea', 'Rhea americana'),
  ('Darwin’s rhea', 50, 'lesser rhea', 'darwins rhea', 'puna rhea', 'Rhea pennata'),
  ('Northern cassowary', 70, 'Casuarius unappendiculatus'),
  ('Dwarf cassowary', 75, 'Casuarius bennetti'))
q('p011', 'Name a member of the crow family, Corvidae, that breeds in Europe.', ['birds'],
  ('Carrion crow', 5, 'crow', 'Corvus corone'),
  ('Eurasian magpie', 5, 'magpie', 'Pica pica'),
  ('Common raven', 10, 'raven', 'Corvus corax'),
  ('Western jackdaw', 15, 'jackdaw', 'Coloeus monedula', 'Corvus monedula'),
  ('Rook', 15, 'Corvus frugilegus'),
  ('Eurasian jay', 20, 'jay', 'Garrulus glandarius'),
  ('Hooded crow', 30, 'hoodie', 'Corvus cornix'),
  ('Red-billed chough', 40, 'chough', 'Pyrrhocorax pyrrhocorax'),
  ('Alpine chough', 50, 'yellow billed chough', 'Pyrrhocorax graculus'),
  ('Spotted nutcracker', 55, 'nutcracker', 'Nucifraga caryocatactes'),
  ('Siberian jay', 70, 'Perisoreus infaustus'),
  ('Iberian magpie', 75, 'azure winged magpie', 'Cyanopica cooki'))
q('p012', 'Name a living species of flamingo.', ['birds'],
  ('Greater flamingo', 5, 'Phoenicopterus roseus'),
  ('American flamingo', 15, 'caribbean flamingo', 'Phoenicopterus ruber'),
  ('Lesser flamingo', 20, 'Phoeniconaias minor'),
  ('Chilean flamingo', 30, 'Phoenicopterus chilensis'),
  ('Andean flamingo', 50, 'Phoenicoparrus andinus'),
  ('James’s flamingo', 70, 'james flamingo', 'jamess flamingo', 'puna flamingo', 'Phoenicoparrus jamesi'))
q('p013', 'Name a living species of kiwi.', ['birds'],
  ('North Island brown kiwi', 10, 'brown kiwi', 'north island kiwi', 'Apteryx mantelli'),
  ('Great spotted kiwi', 25, 'roroa', 'Apteryx haastii'),
  ('Little spotted kiwi', 30, 'Apteryx owenii'),
  ('Southern brown kiwi', 40, 'tokoeka', 'southern kiwi', 'Apteryx australis'),
  ('Okarito kiwi', 60, 'rowi', 'okarito brown kiwi', 'Apteryx rowi'))
q('p014', 'Name a living crocodilian native to the Americas.', ['reptiles'],
  ('American alligator', 5, 'alligator', 'Alligator mississippiensis'),
  ('American crocodile', 15, 'Crocodylus acutus'),
  ('Spectacled caiman', 20, 'common caiman', 'caiman', 'Caiman crocodilus'),
  ('Black caiman', 30, 'Melanosuchus niger'),
  ('Cuban crocodile', 50, 'Crocodylus rhombifer'),
  ('Orinoco crocodile', 50, 'Crocodylus intermedius'),
  ('Morelet’s crocodile', 60, 'morelets crocodile', 'mexican crocodile', 'Crocodylus moreletii'),
  ('Broad-snouted caiman', 65, 'Caiman latirostris'),
  ('Yacare caiman', 65, 'jacare caiman', 'paraguayan caiman', 'Caiman yacare'),
  ('Cuvier’s dwarf caiman', 70, 'cuviers dwarf caiman', 'dwarf caiman', 'Paleosuchus palpebrosus'),
  ('Schneider’s dwarf caiman', 80, 'schneiders dwarf caiman', 'smooth fronted caiman', 'Paleosuchus trigonatus'))
q('p015', 'Name a living species of sea turtle.', ['reptiles', 'marine'],
  ('Green turtle', 5, 'green sea turtle', 'Chelonia mydas'),
  ('Leatherback', 10, 'leatherback turtle', 'Dermochelys coriacea'),
  ('Loggerhead', 10, 'loggerhead turtle', 'Caretta caretta'),
  ('Hawksbill', 20, 'hawksbill turtle', 'Eretmochelys imbricata'),
  ('Olive ridley', 35, 'olive ridley turtle', 'pacific ridley', 'Lepidochelys olivacea'),
  ('Kemp’s ridley', 45, 'kemps ridley', 'atlantic ridley', 'Lepidochelys kempii'),
  ('Flatback', 60, 'flatback turtle', 'Natator depressus'))
q('p016', 'Name one of the three living orders of amphibians (scientific or common name).', ['reptiles', 'classification'],
  ('Frogs and toads', 5, 'frogs', 'toads', 'frog', 'Anura', 'Salientia'),
  ('Salamanders and newts', 15, 'salamanders', 'newts', 'Caudata', 'Urodela'),
  ('Caecilians', 45, 'caecilian', 'Gymnophiona', 'Apoda'))
q('p017', 'Name one of the four living orders of reptiles (scientific or common name).', ['reptiles', 'classification'],
  ('Squamata', 10, 'lizards', 'snakes', 'lizards and snakes', 'squamates'),
  ('Testudines', 10, 'turtles', 'tortoises', 'turtles and tortoises', 'Chelonia', 'testudinata'),
  ('Crocodilia', 10, 'crocodilians', 'crocodiles', 'Crocodylia'),
  ('Rhynchocephalia', 60, 'tuatara', 'sphenodontia'))
q('p018', 'Name a living species of baleen whale.', ['marine', 'mammals'],
  ('Blue whale', 5, 'Balaenoptera musculus'),
  ('Humpback whale', 5, 'humpback', 'Megaptera novaeangliae'),
  ('Grey whale', 15, 'gray whale', 'Eschrichtius robustus'),
  ('Common minke whale', 15, 'minke', 'minke whale', 'Balaenoptera acutorostrata'),
  ('Fin whale', 20, 'finback', 'Balaenoptera physalus'),
  ('Right whale', 30, 'north atlantic right whale', 'southern right whale', 'north pacific right whale', 'Eubalaena'),
  ('Bowhead whale', 35, 'bowhead', 'greenland right whale', 'Balaena mysticetus'),
  ('Sei whale', 40, 'Balaenoptera borealis'),
  ('Bryde’s whale', 50, 'brydes whale', 'edens whale', 'Balaenoptera brydei', 'Balaenoptera edeni'),
  ('Antarctic minke whale', 50, 'Balaenoptera bonaerensis'),
  ('Pygmy right whale', 70, 'Caperea marginata'),
  ('Omura’s whale', 80, 'omuras whale', 'Balaenoptera omurai'),
  ('Rice’s whale', 85, 'rices whale', 'gulf of mexico whale', 'gulf of america whale', 'Balaenoptera ricei'))
q('p019', 'Name one of the three kinds of coral reef Darwin described in 1842.', ['marine', 'naturalists'],
  ('Barrier reef', 5, 'barrier'), ('Atoll', 15, 'atolls'), ('Fringing reef', 30, 'fringing'))
q('p020', 'Name a living order of cephalopods (scientific or common name).', ['marine', 'invertebrates'],
  ('Octopuses', 5, 'octopus', 'octopuses', 'octopi', 'Octopoda'),
  ('Squid', 5, 'squids', 'Teuthida', 'Myopsida', 'Oegopsida'),
  ('Cuttlefish', 10, 'Sepiida'),
  ('Nautiluses', 20, 'nautilus', 'Nautilida'),
  ('Vampire squid', 45, 'Vampyromorphida'),
  ('Bobtail squid', 60, 'Sepiolida', 'bobtail squids'),
  ('Ram’s horn squid', 75, 'rams horn squid', 'Spirulida', 'Spirula'),
  ('Pygmy squids', 85, 'pygmy squid', 'Idiosepida', 'Idiosepiida', 'Idiosepius'), ('Bathyteuthida', 90, 'bathyteuthids'))
q('p021', 'Name a living species of sirenian (sea cow).', ['marine', 'mammals'],
  ('West Indian manatee', 5, 'manatee', 'florida manatee', 'antillean manatee', 'Trichechus manatus'),
  ('Dugong', 10, 'Dugong dugon'),
  ('Amazonian manatee', 40, 'Trichechus inunguis'),
  ('West African manatee', 45, 'african manatee', 'Trichechus senegalensis'))
q('p022', 'Name one of the five depth zones of the open ocean.', ['marine', 'habitats'],
  ('Epipelagic', 10, 'sunlight zone', 'sunlit zone', 'euphotic zone', 'photic zone'),
  ('Mesopelagic', 20, 'twilight zone', 'dysphotic zone'),
  ('Bathypelagic', 30, 'midnight zone', 'aphotic zone', 'bathyal zone'),
  ('Abyssopelagic', 35, 'abyssal zone', 'abyss', 'abyssal'),
  ('Hadopelagic', 50, 'hadal zone', 'hadal', 'the trenches'))
q('p023', 'Name an insect order (scientific or common name).', ['invertebrates', 'classification'],
  ('Coleoptera', 5, 'beetles'), ('Lepidoptera', 5, 'butterflies', 'moths', 'butterflies and moths'),
  ('Diptera', 10, 'flies', 'true flies'), ('Hymenoptera', 10, 'bees', 'wasps', 'ants', 'sawflies'),
  ('Hemiptera', 20, 'true bugs', 'bugs', 'aphids', 'cicadas'), ('Orthoptera', 20, 'grasshoppers', 'crickets', 'locusts'),
  ('Odonata', 25, 'dragonflies', 'damselflies'), ('Blattodea', 35, 'cockroaches', 'termites', 'roaches', 'Isoptera'),
  ('Mantodea', 35, 'mantises', 'praying mantises', 'mantids'), ('Phasmatodea', 40, 'stick insects', 'leaf insects', 'phasmids', 'Phasmida'),
  ('Dermaptera', 45, 'earwigs'), ('Ephemeroptera', 45, 'mayflies'), ('Siphonaptera', 45, 'fleas'),
  ('Trichoptera', 55, 'caddisflies', 'caddis flies'), ('Plecoptera', 60, 'stoneflies'), ('Neuroptera', 55, 'lacewings', 'antlions'),
  ('Psocodea', 60, 'lice', 'booklice', 'barklice', 'Phthiraptera', 'Psocoptera'), ('Thysanoptera', 65, 'thrips'),
  ('Zygentoma', 65, 'silverfish', 'firebrats', 'Thysanura'), ('Megaloptera', 75, 'alderflies', 'dobsonflies'),
  ('Mecoptera', 75, 'scorpionflies'), ('Raphidioptera', 85, 'snakeflies'), ('Archaeognatha', 85, 'jumping bristletails', 'bristletails'),
  ('Strepsiptera', 85, 'twisted wing parasites', 'twisted winged insects'), ('Embioptera', 90, 'webspinners', 'Embiidina'),
  ('Zoraptera', 95, 'angel insects'), ('Grylloblattodea', 95, 'ice crawlers', 'rock crawlers', 'Notoptera'),
  ('Mantophasmatodea', 95, 'heelwalkers', 'heel walkers', 'gladiators'))
q('p024', 'Name a living species of horseshoe crab.', ['invertebrates', 'tough'],
  ('Atlantic horseshoe crab', 10, 'american horseshoe crab', 'Limulus polyphemus', 'Limulus'),
  ('Tri-spine horseshoe crab', 50, 'tri spine', 'chinese horseshoe crab', 'japanese horseshoe crab', 'Tachypleus tridentatus'),
  ('Mangrove horseshoe crab', 60, 'Carcinoscorpius rotundicauda'),
  ('Coastal horseshoe crab', 70, 'indo pacific horseshoe crab', 'Tachypleus gigas'))
q('p025', 'Name a class of molluscs (scientific or common name).', ['invertebrates', 'classification'],
  ('Gastropoda', 5, 'gastropods', 'snails', 'slugs', 'snails and slugs'),
  ('Bivalvia', 5, 'bivalves', 'clams', 'mussels', 'oysters', 'Pelecypoda', 'Lamellibranchia'),
  ('Cephalopoda', 10, 'cephalopods'),
  ('Polyplacophora', 40, 'chitons', 'Amphineura'),
  ('Scaphopoda', 55, 'tusk shells', 'tooth shells'),
  ('Monoplacophora', 80, 'monoplacophorans'),
  ('Solenogastres', 85, 'Aplacophora', 'Neomeniomorpha', 'solenogasters'),
  ('Caudofoveata', 90, 'Chaetodermomorpha'))
q('p026', 'Name an animal phylum (scientific or common name).', ['classification'],
  ('Chordata', 5, 'chordates'), ('Arthropoda', 5, 'arthropods'), ('Mollusca', 5, 'molluscs', 'mollusks'),
  ('Cnidaria', 15, 'cnidarians', 'jellyfish', 'corals'), ('Annelida', 15, 'annelids', 'segmented worms', 'earthworms'),
  ('Echinodermata', 15, 'echinoderms'), ('Porifera', 20, 'sponges'), ('Platyhelminthes', 25, 'flatworms'),
  ('Nematoda', 25, 'nematodes', 'roundworms'), ('Tardigrada', 40, 'tardigrades', 'water bears'),
  ('Ctenophora', 45, 'comb jellies', 'ctenophores'), ('Bryozoa', 50, 'bryozoans', 'moss animals', 'Ectoprocta'),
  ('Rotifera', 50, 'rotifers'), ('Brachiopoda', 50, 'brachiopods', 'lamp shells'), ('Onychophora', 60, 'velvet worms'),
  ('Nemertea', 60, 'ribbon worms', 'nemerteans'), ('Chaetognatha', 65, 'arrow worms'), ('Hemichordata', 65, 'acorn worms', 'hemichordates'),
  ('Placozoa', 75, 'placozoans', 'Trichoplax'), ('Priapulida', 80, 'penis worms', 'priapulids'), ('Phoronida', 80, 'horseshoe worms', 'phoronids'),
  ('Nematomorpha', 80, 'horsehair worms', 'gordian worms'), ('Acanthocephala', 80, 'thorny headed worms'), ('Xenacoelomorpha', 85, 'acoels'),
  ('Gastrotricha', 85, 'gastrotrichs', 'hairybellies'), ('Kinorhyncha', 85, 'mud dragons', 'kinorhynchs'), ('Entoprocta', 85, 'Kamptozoa', 'entoprocts'),
  ('Loricifera', 90, 'loriciferans'), ('Gnathostomulida', 90, 'jaw worms'), ('Cycliophora', 95, 'Symbion'),
  ('Micrognathozoa', 95, 'Limnognathia'), ('Orthonectida', 95, 'orthonectids'), ('Dicyemida', 95, 'Rhombozoa', 'dicyemids'))
q('p027', 'Name an order of arachnids (scientific or common name).', ['invertebrates'],
  ('Araneae', 5, 'spiders'), ('Scorpiones', 5, 'scorpions'), ('Acari', 15, 'mites', 'ticks', 'mites and ticks', 'Acariformes', 'Parasitiformes'),
  ('Opiliones', 30, 'harvestmen', 'daddy longlegs'), ('Pseudoscorpiones', 40, 'pseudoscorpions', 'false scorpions', 'book scorpions'),
  ('Solifugae', 45, 'camel spiders', 'sun spiders', 'wind scorpions', 'solifuges'), ('Amblypygi', 60, 'whip spiders', 'tailless whip scorpions'),
  ('Thelyphonida', 65, 'whip scorpions', 'vinegaroons', 'Uropygi'), ('Xiphosura', 70, 'horseshoe crabs'),
  ('Schizomida', 85, 'short tailed whipscorpions', 'schizomids'), ('Palpigradi', 90, 'microwhip scorpions', 'micro whip scorpions'),
  ('Ricinulei', 90, 'hooded tickspiders', 'hooded tick spiders'))
q('p028', 'Name one of the four groups of living gymnosperms.', ['plants'],
  ('Conifers', 5, 'conifer', 'Pinophyta', 'Coniferae', 'pines'),
  ('Ginkgo', 20, 'maidenhair tree', 'Ginkgo biloba', 'Ginkgophyta', 'ginkgos'),
  ('Cycads', 25, 'cycad', 'Cycadophyta', 'sago palm'),
  ('Gnetophytes', 60, 'Gnetales', 'Gnetophyta', 'Welwitschia', 'Ephedra', 'Gnetum'))
q('p029', 'Name a genus of carnivorous plants.', ['plants'],
  ('Dionaea', 5, 'venus flytrap', 'venus fly trap'), ('Drosera', 15, 'sundews', 'sundew'),
  ('Nepenthes', 15, 'tropical pitcher plants', 'monkey cups'), ('Sarracenia', 25, 'north american pitcher plants', 'trumpet pitchers'),
  ('Pinguicula', 40, 'butterworts', 'butterwort'), ('Utricularia', 40, 'bladderworts', 'bladderwort'),
  ('Darlingtonia', 55, 'cobra lily', 'california pitcher plant'), ('Cephalotus', 65, 'albany pitcher plant'),
  ('Aldrovanda', 70, 'waterwheel plant'), ('Heliamphora', 70, 'sun pitchers', 'marsh pitchers'),
  ('Genlisea', 80, 'corkscrew plants'), ('Byblis', 80, 'rainbow plants'), ('Drosophyllum', 80, 'dewy pine', 'portuguese sundew'),
  ('Roridula', 85), ('Triphyophyllum', 90), ('Brocchinia', 90), ('Philcoxia', 95), ('Triantha', 95, 'false asphodel'))
q('p030', 'Name a flowering-plant family with more than 10,000 species.', ['plants'],
  ('Orchidaceae', 10, 'orchids', 'orchid family'), ('Asteraceae', 15, 'daisies', 'daisy family', 'Compositae', 'composites', 'sunflower family'),
  ('Fabaceae', 20, 'legumes', 'pea family', 'Leguminosae', 'bean family'), ('Poaceae', 30, 'grasses', 'grass family', 'Gramineae'),
  ('Rubiaceae', 70, 'coffee family', 'madder family', 'bedstraw family'))
q('p031', 'Name a living species of baobab (genus Adansonia).', ['plants', 'tough'],
  ('African baobab', 10, 'baobab', 'Adansonia digitata'),
  ('Grandidier’s baobab', 40, 'grandidiers baobab', 'Adansonia grandidieri'),
  ('Boab', 45, 'australian baobab', 'Adansonia gregorii'),
  ('Adansonia za', 75, 'za baobab', 'za'), ('Adansonia rubrostipa', 80, 'fony baobab', 'fony'),
  ('Adansonia madagascariensis', 80, 'madagascar baobab'), ('Adansonia perrieri', 90, 'perriers baobab'),
  ('Adansonia suarezensis', 90, 'suarez baobab'))
q('p032', 'Name a part of a flower.', ['plants'],
  ('Petal', 5, 'petals'), ('Stamen', 10, 'stamens'), ('Sepal', 15, 'sepals'), ('Stigma', 15), ('Pistil', 20),
  ('Anther', 20, 'anthers'), ('Ovary', 20), ('Style', 30), ('Filament', 30), ('Carpel', 35, 'carpels', 'gynoecium'),
  ('Ovule', 40, 'ovules'), ('Receptacle', 50, 'torus', 'thalamus'), ('Nectary', 55, 'nectaries'), ('Pedicel', 60, 'flower stalk'),
  ('Tepal', 70, 'tepals'), ('Corolla', 40), ('Calyx', 40), ('Androecium', 60), ('Perianth', 65))
q('p033', 'Name a living species of redwood (subfamily Sequoioideae).', ['plants', 'records'],
  ('Coast redwood', 10, 'californian redwood', 'california redwood', 'Sequoia sempervirens'),
  ('Giant sequoia', 10, 'sierra redwood', 'wellingtonia', 'giant redwood', 'Sequoiadendron giganteum'),
  ('Dawn redwood', 45, 'Metasequoia glyptostroboides', 'Metasequoia'))
q('p034', 'Name a growth form of lichen.', ['fungi'],
  ('Crustose', 10, 'crusty'), ('Foliose', 15, 'leafy'), ('Fruticose', 20, 'shrubby', 'bushy'),
  ('Squamulose', 50, 'scaly'), ('Leprose', 60, 'powdery'), ('Filamentous', 70, 'filamentose', 'hair like'),
  ('Gelatinous', 75, 'jelly'), ('Umbilicate', 80), ('Placodioid', 85, 'placodioid lichen'))
q('p035', 'Name a phylum of fungi.', ['fungi', 'classification', 'tough'],
  ('Basidiomycota', 15, 'basidiomycetes', 'club fungi'), ('Ascomycota', 15, 'ascomycetes', 'sac fungi'),
  ('Chytridiomycota', 40, 'chytrids'), ('Mucoromycota', 50, 'Zygomycota', 'zygomycetes', 'pin moulds'),
  ('Glomeromycota', 60, 'arbuscular mycorrhizal fungi'), ('Microsporidia', 75, 'microsporidians'),
  ('Blastocladiomycota', 85), ('Neocallimastigomycota', 90), ('Zoopagomycota', 90), ('Cryptomycota', 90, 'Rozellomycota'),
  ('Entomophthoromycota', 90), ('Kickxellomycota', 95), ('Mortierellomycota', 95), ('Olpidiomycota', 95), ('Monoblepharomycota', 95),
  ('Basidiobolomycota', 95), ('Calcarisporiellomycota', 95), ('Aphelidiomycota', 95), ('Sanchytriomycota', 95), ('Entorrhizomycota', 95))
q('p036', 'Name a truffle species that Italy’s 1985 truffle law allows to be sold fresh.', ['fungi'],
  ('White truffle', 10, 'alba truffle', 'italian white truffle', 'tartufo bianco', 'Tuber magnatum'),
  ('Périgord black truffle', 10, 'black truffle', 'perigord truffle', 'norcia truffle', 'tartufo nero pregiato', 'Tuber melanosporum'),
  ('Summer truffle', 25, 'scorzone', 'black summer truffle', 'Tuber aestivum'),
  ('Burgundy truffle', 40, 'tartufo uncinato', 'uncinato', 'Tuber uncinatum'),
  ('Bianchetto truffle', 50, 'bianchetto', 'whitish truffle', 'marzuolo', 'Tuber borchii', 'Tuber albidum'),
  ('Winter truffle', 55, 'tartufo nero d inverno', 'musky truffle', 'moscato', 'Tuber brumale'),
  ('Smooth black truffle', 65, 'tartufo nero liscio', 'Tuber macrosporum'),
  ('Bagnoli truffle', 70, 'tartufo nero ordinario', 'Tuber mesentericum'))
q('p037', 'Name a species of Galápagos finch (one of Darwin’s finches).', ['evolution', 'birds', 'tough'],
  ('Large ground finch', 15, 'Geospiza magnirostris'), ('Medium ground finch', 15, 'Geospiza fortis'),
  ('Small ground finch', 20, 'Geospiza fuliginosa'), ('Woodpecker finch', 20, 'Camarhynchus pallidus'),
  ('Vampire ground finch', 25, 'vampire finch', 'Geospiza septentrionalis'), ('Common cactus finch', 30, 'cactus finch', 'Geospiza scandens'),
  ('Large tree finch', 35, 'Camarhynchus psittacula'), ('Small tree finch', 40, 'Camarhynchus parvulus'),
  ('Medium tree finch', 50, 'charles tree finch', 'Camarhynchus pauper'), ('Mangrove finch', 50, 'Camarhynchus heliobates'),
  ('Vegetarian finch', 50, 'Platyspiza crassirostris'), ('Green warbler-finch', 55, 'warbler finch', 'Certhidea olivacea'),
  ('Grey warbler-finch', 65, 'gray warbler finch', 'Certhidea fusca'), ('Sharp-beaked ground finch', 70, 'Geospiza difficilis'),
  ('Española cactus finch', 75, 'large cactus finch', 'espanola cactus finch', 'Geospiza conirostris'),
  ('Genovesa cactus finch', 85, 'Geospiza propinqua'), ('Genovesa ground finch', 85, 'Geospiza acutirostris'))
q('p038', 'Name a species in the human genus, Homo.', ['evolution'],
  ('Homo sapiens', 5, 'modern humans', 'humans', 'sapiens'), ('Homo neanderthalensis', 5, 'neanderthals', 'neanderthal', 'neandertal'),
  ('Homo erectus', 10, 'erectus', 'java man', 'peking man'), ('Homo habilis', 20, 'habilis', 'handy man'),
  ('Homo floresiensis', 30, 'hobbit', 'floresiensis', 'flores man'), ('Homo heidelbergensis', 35, 'heidelbergensis'),
  ('Homo naledi', 40, 'naledi'), ('Denisovans', 40, 'denisovan', 'Homo denisova'), ('Homo ergaster', 50, 'ergaster', 'turkana boy'),
  ('Homo rudolfensis', 60, 'rudolfensis'), ('Homo antecessor', 60, 'antecessor'), ('Homo luzonensis', 70, 'luzonensis'),
  ('Homo longi', 80, 'dragon man', 'longi', 'harbin man'), ('Homo georgicus', 85, 'georgicus', 'dmanisi'),
  ('Homo rhodesiensis', 85, 'rhodesiensis', 'kabwe', 'broken hill man'), ('Homo juluensis', 90, 'juluensis'), ('Homo bodoensis', 90, 'bodoensis'))
q('p039', 'Name one of the three domains of life.', ['classification'],
  ('Bacteria', 5, 'eubacteria'), ('Eukaryota', 10, 'eukaryotes', 'Eukarya'), ('Archaea', 25, 'archaebacteria', 'archaeans'))
q('p040', 'Name a geological epoch of the Cenozoic era.', ['fossils'],
  ('Holocene', 10), ('Pleistocene', 15), ('Miocene', 25), ('Eocene', 25), ('Pliocene', 30),
  ('Palaeocene', 35, 'paleocene'), ('Oligocene', 40))
q('p041', 'Name a non-avian dinosaur genus named from fossils found in Antarctica.', ['fossils', 'tough'],
  ('Cryolophosaurus', 30, 'elvisaurus'), ('Antarctopelta', 60), ('Glacialisaurus', 70), ('Trinisaura', 80),
  ('Morrosaurus', 85), ('Imperobator', 90))
q('p042', 'Name a group of extinct Mesozoic marine reptiles.', ['fossils', 'marine'],
  ('Ichthyosaurs', 10, 'ichthyosaur', 'Ichthyosauria'), ('Plesiosaurs', 10, 'plesiosaur', 'Plesiosauria', 'elasmosaurs', 'elasmosaur', 'polycotylids'),
  ('Mosasaurs', 20, 'mosasaur', 'Mosasauridae'), ('Pliosaurs', 25, 'pliosaur', 'Pliosauridae'),
  ('Nothosaurs', 55, 'nothosaur', 'Nothosauria'), ('Placodonts', 60, 'placodont', 'Placodontia'),
  ('Thalattosaurs', 80, 'thalattosaur', 'Thalattosauria'), ('Metriorhynchids', 85, 'metriorhynchid', 'thalattosuchians', 'marine crocodiles', 'teleosaurids', 'teleosauroids'),
  ('Protostegids', 75, 'protostegid', 'archelon', 'giant sea turtles'),
  ('Pachypleurosaurs', 85, 'pachypleurosaur'), ('Hupehsuchians', 90, 'hupehsuchian', 'Hupehsuchia'))
q('p043', 'Name a species of mammoth (genus Mammuthus).', ['extinction'],
  ('Woolly mammoth', 5, 'woolly', 'Mammuthus primigenius'), ('Columbian mammoth', 20, 'Mammuthus columbi', 'jeffersonian mammoth', 'Mammuthus jeffersonii'),
  ('Steppe mammoth', 40, 'Mammuthus trogontherii'), ('Pygmy mammoth', 45, 'channel islands mammoth', 'Mammuthus exilis'),
  ('Southern mammoth', 60, 'Mammuthus meridionalis'), ('Cretan dwarf mammoth', 75, 'Mammuthus creticus'),
  ('Sardinian dwarf mammoth', 80, 'Mammuthus lamarmorai'), ('Mammuthus rumanus', 90, 'rumanus'),
  ('Mammuthus subplanifrons', 90, 'subplanifrons'), ('Mammuthus africanavus', 90, 'africanavus', 'north african mammoth'))
q('p044', 'Name a species of the sabre-toothed cat Smilodon.', ['extinction'],
  ('Smilodon fatalis', 15, 'fatalis', 'smilodon'), ('Smilodon populator', 50, 'populator'), ('Smilodon gracilis', 70, 'gracilis'))
q('p045', 'Name a scientist or artist who sailed on Cook’s Endeavour voyage, 1768–1771.', ['naturalists', 'expeditions'],
  ('Joseph Banks', 5, 'banks', 'sir joseph banks'), ('Daniel Solander', 30, 'solander'), ('Sydney Parkinson', 40, 'parkinson'),
  ('Charles Green', 60, 'green'), ('Herman Spöring', 75, 'sporing', 'herman sporing', 'spöring'), ('Alexander Buchan', 75, 'buchan'))
q('p046', 'Name one of Charles Darwin’s ten children.', ['naturalists'],
  ('Annie Darwin', 20, 'annie', 'anne', 'anne elizabeth darwin'), ('Francis Darwin', 25, 'francis', 'frank darwin'),
  ('George Darwin', 30, 'george', 'george howard darwin'), ('William Darwin', 35, 'william', 'william erasmus darwin'),
  ('Leonard Darwin', 40, 'leonard'), ('Horace Darwin', 45, 'horace'), ('Henrietta Darwin', 45, 'henrietta', 'etty', 'henrietta litchfield'),
  ('Elizabeth Darwin', 55, 'elizabeth', 'bessy'), ('Mary Darwin', 70, 'mary', 'mary eleanor darwin'), ('Charles Waring Darwin', 75, 'charles waring'))
q('p047', 'Name a scientist who shared the 1973 Nobel Prize for discoveries in animal behaviour.', ['naturalists', 'behaviour'],
  ('Konrad Lorenz', 15, 'lorenz'), ('Niko Tinbergen', 35, 'tinbergen', 'nikolaas tinbergen'), ('Karl von Frisch', 45, 'von frisch', 'frisch'))
q('p048', 'Name one of “Leakey’s Angels”, the three women Louis Leakey sent to study great apes.', ['naturalists', 'behaviour'],
  ('Jane Goodall', 5, 'goodall'), ('Dian Fossey', 15, 'fossey'), ('Biruté Galdikas', 50, 'birute galdikas', 'galdikas'))
q('p049', 'Name a series in David Attenborough’s “Life” sequence for the BBC, 1979–2008.', ['naturalists', 'media'],
  ('Life on Earth', 10), ('The Living Planet', 35, 'living planet'), ('The Trials of Life', 35, 'trials of life'),
  ('Life in the Freezer', 40), ('The Private Life of Plants', 30, 'private life of plants'), ('The Life of Birds', 25, 'life of birds'),
  ('The Life of Mammals', 25, 'life of mammals'), ('Life in the Undergrowth', 40), ('Life in Cold Blood', 45))
q('p050', 'Name a book by Charles Darwin.', ['naturalists', 'evolution'],
  ('On the Origin of Species', 5, 'origin of species', 'the origin of species', 'the origin'),
  ('The Descent of Man', 20, 'descent of man'), ('The Voyage of the Beagle', 25, 'voyage of the beagle', 'journal of researches'),
  ('The Autobiography of Charles Darwin', 45, 'autobiography'),
  ('The Expression of the Emotions in Man and Animals', 45, 'expression of the emotions', 'the expression of emotions'),
  ('The Structure and Distribution of Coral Reefs', 50, 'coral reefs', 'structure and distribution of coral reefs'),
  ('The Formation of Vegetable Mould through the Action of Worms', 50, 'worms', 'earthworms', 'vegetable mould'),
  ('The Variation of Animals and Plants under Domestication', 60, 'variation under domestication', 'variation of animals and plants'),
  ('Insectivorous Plants', 65), ('The Fertilisation of Orchids', 65, 'orchids', 'fertilisation of orchids', 'various contrivances'),
  ('Climbing Plants', 75, 'the movements and habits of climbing plants'), ('A Monograph on the Cirripedia', 80, 'barnacles', 'cirripedia'),
  ('The Power of Movement in Plants', 80, 'power of movement'), ('Volcanic Islands', 85, 'geological observations on volcanic islands'),
  ('The Effects of Cross and Self Fertilisation', 85, 'cross and self fertilisation'),
  ('The Different Forms of Flowers', 85, 'different forms of flowers'),
  ('Geological Observations on South America', 85, 'south america'), ('The Zoology of the Voyage of HMS Beagle', 85, 'zoology of the voyage'))
q('p051', 'Name a ship used on one of James Cook’s three Pacific voyages.', ['expeditions'],
  ('Endeavour', 5, 'hms endeavour'), ('Resolution', 20, 'hms resolution'), ('Discovery', 35, 'hms discovery'), ('Adventure', 45, 'hms adventure'))
q('p052', 'Name a ship or boat of Scott’s or Shackleton’s Antarctic expeditions, 1901–1922.', ['expeditions'],
  ('Endurance', 5), ('Discovery', 20, 'rrs discovery'), ('Terra Nova', 20), ('James Caird', 30, 'the james caird'),
  ('Nimrod', 40), ('Quest', 50), ('Aurora', 55, 'sy aurora'), ('Morning', 75, 'sy morning'))
q('p053', 'Name a member of Alexander von Humboldt’s American expedition, 1799–1804.', ['expeditions', 'naturalists'],
  ('Alexander von Humboldt', 5, 'humboldt', 'von humboldt'), ('Aimé Bonpland', 40, 'bonpland', 'aime bonpland'),
  ('Carlos Montúfar', 80, 'montufar', 'carlos montufar'))
q('p054', 'Name a category of type specimen used in naming species.', ['museums', 'classification'],
  ('Holotype', 5), ('Paratype', 15), ('Syntype', 35), ('Lectotype', 40), ('Neotype', 45), ('Allotype', 60),
  ('Isotype', 65), ('Paralectotype', 70), ('Topotype', 70), ('Epitype', 80), ('Hapantotype', 90), ('Isolectotype', 85))
q('p055', 'Name a city whose botanic garden was inscribed as a UNESCO World Heritage Site, 1997–2015.', ['museums', 'plants'],
  ('London', 5, 'kew', 'kew gardens', 'royal botanic gardens kew'), ('Singapore', 30, 'singapore botanic gardens'),
  ('Padua', 40, 'padova', 'orto botanico di padova'))
q('p056', 'Name a terrestrial biome.', ['habitats'],
  ('Tropical rainforest', 5, 'rainforest', 'tropical moist forest', 'jungle'), ('Desert', 5, 'deserts', 'xeric shrubland', 'deserts and xeric shrublands'),
  ('Tundra', 10, 'arctic tundra', 'alpine tundra'), ('Savanna', 10, 'savannah', 'tropical grassland'),
  ('Taiga', 15, 'boreal forest', 'boreal'), ('Temperate deciduous forest', 15, 'deciduous forest', 'temperate broadleaf forest', 'temperate forest'),
  ('Temperate grassland', 20, 'grassland', 'steppe', 'prairie', 'pampas', 'veld'),
  ('Mediterranean scrub', 35, 'mediterranean forest', 'chaparral', 'maquis', 'fynbos', 'mediterranean woodland'),
  ('Temperate rainforest', 35), ('Mangroves', 40, 'mangrove', 'mangrove forest'),
  ('Montane grassland', 45, 'montane grasslands and shrublands', 'alpine meadow', 'paramo', 'puna'),
  ('Temperate coniferous forest', 40, 'coniferous forest'), ('Tropical dry forest', 45, 'tropical dry broadleaf forest', 'monsoon forest'),
  ('Flooded grassland', 60, 'flooded grasslands and savannas', 'wetland'))
q('p057', 'Name one of the African Great Lakes.', ['habitats'],
  ('Lake Victoria', 5, 'victoria', 'victoria nyanza'), ('Lake Tanganyika', 15, 'tanganyika'), ('Lake Malawi', 15, 'malawi', 'lake nyasa', 'nyasa'),
  ('Lake Turkana', 35, 'turkana', 'lake rudolf'), ('Lake Albert', 40, 'albert'), ('Lake Kivu', 50, 'kivu'), ('Lake Edward', 55, 'edward'))
q('p058', 'Name an animal scientists have dated to more than 200 years old.', ['records'],
  ('Greenland shark', 15, 'Somniosus microcephalus'), ('Bowhead whale', 25, 'bowhead', 'Balaena mysticetus'),
  ('Ocean quahog', 45, 'quahog', 'icelandic cyprine', 'Arctica islandica', 'ming the clam'),
  ('Freshwater pearl mussel', 60, 'pearl mussel', 'Margaritifera margaritifera'), ('Sponges', 55, 'sponge', 'glass sponge', 'Monorhaphis', 'barrel sponge', 'giant barrel sponge', 'antarctic sponge', 'Xestospongia'),
  ('Deep-sea coral', 55, 'black coral', 'gold coral', 'Leiopathes', 'Gerardia', 'coral'), ('Red sea urchin', 70, 'Mesocentrotus franciscanus'),
  ('Rougheye rockfish', 80, 'Sebastes aleutianus'), ('Tubeworm', 75, 'tube worm', 'Escarpia', 'Lamellibrachia'))
q('p059', 'Name an order of living mammals (scientific or common name).', ['mammals', 'classification'],
  ('Rodentia', 5, 'rodents'), ('Primates', 5, 'primate'), ('Carnivora', 5, 'carnivorans', 'carnivores'),
  ('Chiroptera', 10, 'bats'), ('Artiodactyla', 15, 'even toed ungulates', 'cetartiodactyla'), ('Cetacea', 15, 'whales', 'whales and dolphins', 'cetaceans'),
  ('Lagomorpha', 20, 'rabbits', 'hares', 'pikas', 'lagomorphs'), ('Perissodactyla', 25, 'odd toed ungulates'),
  ('Proboscidea', 30, 'elephants'), ('Sirenia', 30, 'sea cows', 'manatees', 'sirenians'), ('Monotremata', 30, 'monotremes'),
  ('Eulipotyphla', 45, 'insectivores', 'insectivora', 'shrews', 'hedgehogs', 'moles'), ('Pholidota', 45, 'pangolins'),
  ('Pilosa', 50, 'anteaters', 'sloths', 'xenarthra'), ('Cingulata', 55, 'armadillos'), ('Diprotodontia', 50, 'kangaroos', 'koalas', 'wombats', 'possums'),
  ('Dasyuromorphia', 60, 'dasyurids', 'quolls', 'tasmanian devils'), ('Didelphimorphia', 60, 'opossums'), ('Hyracoidea', 60, 'hyraxes'),
  ('Tubulidentata', 60, 'aardvark', 'aardvarks'), ('Peramelemorphia', 70, 'bandicoots', 'bilbies'), ('Macroscelidea', 70, 'elephant shrews', 'sengis'),
  ('Afrosoricida', 75, 'tenrecs', 'golden moles'), ('Scandentia', 75, 'treeshrews', 'tree shrews'), ('Dermoptera', 80, 'colugos', 'flying lemurs'),
  ('Notoryctemorphia', 85, 'marsupial moles'), ('Microbiotheria', 90, 'monito del monte'), ('Paucituberculata', 90, 'shrew opossums'))
q('p060', 'Name a living species of zebra.', ['mammals'],
  ('Plains zebra', 5, 'common zebra', 'burchells zebra', 'zebra', 'Equus quagga'), ('Grévy’s zebra', 25, 'grevys zebra', 'imperial zebra', 'Equus grevyi'),
  ('Mountain zebra', 30, 'cape mountain zebra', 'hartmanns mountain zebra', 'Equus zebra'))
q('p061', 'Name a living species of crane (family Gruidae).', ['birds'],
  ('Common crane', 5, 'eurasian crane', 'Grus grus'), ('Red-crowned crane', 15, 'japanese crane', 'manchurian crane', 'Grus japonensis'),
  ('Whooping crane', 15, 'Grus americana'), ('Sandhill crane', 15, 'Antigone canadensis'), ('Grey crowned crane', 20, 'crowned crane', 'Balearica regulorum'),
  ('Sarus crane', 30, 'Antigone antigone'), ('Demoiselle crane', 35, 'Anthropoides virgo', 'Grus virgo'), ('Black crowned crane', 40, 'Balearica pavonina'),
  ('Siberian crane', 40, 'Leucogeranus leucogeranus'), ('Blue crane', 45, 'stanley crane', 'Anthropoides paradiseus'), ('Brolga', 45, 'Antigone rubicunda'),
  ('Wattled crane', 55, 'Bugeranus carunculatus'), ('Black-necked crane', 60, 'Grus nigricollis'), ('Hooded crane', 65, 'Grus monacha'),
  ('White-naped crane', 65, 'Antigone vipio'))
q('p062', 'Name an owl species that breeds in Europe.', ['birds'],
  ('Barn owl', 5, 'Tyto alba'), ('Tawny owl', 5, 'Strix aluco'), ('Little owl', 15, 'Athene noctua'), ('Eurasian eagle-owl', 15, 'eagle owl', 'Bubo bubo'),
  ('Snowy owl', 20, 'Bubo scandiacus'), ('Long-eared owl', 20, 'Asio otus'), ('Short-eared owl', 25, 'Asio flammeus'),
  ('Eurasian scops owl', 35, 'scops owl', 'Otus scops'), ('Great grey owl', 40, 'great gray owl', 'Strix nebulosa'), ('Ural owl', 50, 'Strix uralensis'),
  ('Tengmalm’s owl', 50, 'tengmalms owl', 'boreal owl', 'Aegolius funereus'), ('Eurasian pygmy owl', 50, 'pygmy owl', 'Glaucidium passerinum'),
  ('Northern hawk-owl', 60, 'hawk owl', 'Surnia ulula'), ('Cyprus scops owl', 85, 'Otus cyprius'))
q('p063', 'Name a living species of otter.', ['mammals'],
  ('Eurasian otter', 5, 'european otter', 'otter', 'Lutra lutra'), ('Sea otter', 5, 'Enhydra lutris'), ('Giant otter', 20, 'giant river otter', 'Pteronura brasiliensis'),
  ('North American river otter', 20, 'river otter', 'Lontra canadensis'), ('Asian small-clawed otter', 35, 'small clawed otter', 'Aonyx cinereus'),
  ('Smooth-coated otter', 50, 'Lutrogale perspicillata'), ('African clawless otter', 50, 'cape clawless otter', 'Aonyx capensis'),
  ('Neotropical otter', 60, 'neotropical river otter', 'Lontra longicaudis'), ('Spotted-necked otter', 65, 'speckle throated otter', 'Hydrictis maculicollis'),
  ('Marine otter', 70, 'chungungo', 'Lontra felina'), ('Southern river otter', 75, 'huillin', 'Lontra provocax'), ('Congo clawless otter', 80, 'Aonyx congicus'),
  ('Hairy-nosed otter', 80, 'Lutra sumatrana'))
q('p064', 'Name a living species of tuna in the genus Thunnus.', ['fish', 'marine'],
  ('Atlantic bluefin tuna', 10, 'bluefin', 'bluefin tuna', 'northern bluefin', 'Thunnus thynnus'), ('Yellowfin tuna', 10, 'yellowfin', 'ahi', 'Thunnus albacares'),
  ('Albacore', 15, 'albacore tuna', 'longfin tuna', 'Thunnus alalunga'), ('Bigeye tuna', 25, 'bigeye', 'Thunnus obesus'),
  ('Pacific bluefin tuna', 30, 'Thunnus orientalis'), ('Southern bluefin tuna', 40, 'Thunnus maccoyii'),
  ('Blackfin tuna', 60, 'Thunnus atlanticus'), ('Longtail tuna', 65, 'northern bluefin tuna of australia', 'tongol', 'Thunnus tonggol'))
q('p065', 'Name a living species of lungfish.', ['fish', 'evolution'],
  ('Australian lungfish', 15, 'queensland lungfish', 'Neoceratodus forsteri'), ('South American lungfish', 25, 'Lepidosiren paradoxa'),
  ('Marbled lungfish', 40, 'african lungfish', 'Protopterus aethiopicus'), ('West African lungfish', 55, 'Protopterus annectens'),
  ('Spotted African lungfish', 70, 'slender lungfish', 'Protopterus dolloi'), ('Gilled African lungfish', 75, 'Protopterus amphibius'))
q('p066', 'Name a woman who won the Nobel Prize in Physiology or Medicine, 1901–2025.', ['science'],
  ('Barbara McClintock', 20, 'mcclintock'), ('Tu Youyou', 30, 'youyou tu'), ('Katalin Karikó', 30, 'kariko', 'katalin kariko'),
  ('Gerty Cori', 40, 'cori', 'gerty theresa cori'), ('Rita Levi-Montalcini', 40, 'levi montalcini'), ('Christiane Nüsslein-Volhard', 40, 'nusslein volhard', 'christiane nusslein volhard'),
  ('Françoise Barré-Sinoussi', 45, 'barre sinoussi', 'francoise barre sinoussi'), ('Elizabeth Blackburn', 45, 'blackburn'), ('May-Britt Moser', 45, 'moser', 'may britt moser'),
  ('Gertrude Elion', 55, 'elion', 'gertrude b elion'), ('Rosalyn Yalow', 55, 'yalow', 'rosalyn sussman yalow'), ('Carol Greider', 55, 'greider'),
  ('Linda Buck', 60, 'buck'), ('Mary Brunkow', 70, 'brunkow', 'mary e brunkow'))
q('p067', 'Name one of the eight main ranks of biological classification.', ['classification'],
  ('Species', 5), ('Genus', 5, 'genera'), ('Family', 5), ('Order', 10), ('Class', 10), ('Kingdom', 10),
  ('Phylum', 20, 'division', 'phyla'), ('Domain', 40, 'empire', 'superkingdom'))
q('p068', 'Name a scientist who rediscovered Mendel’s laws of inheritance in 1900.', ['evolution', 'tough'],
  ('Hugo de Vries', 30, 'de vries'), ('Carl Correns', 50, 'correns'), ('Erich von Tschermak', 60, 'tschermak', 'von tschermak'))
q('p069', 'Name one of the seven pea-plant traits Gregor Mendel studied.', ['evolution', 'plants'],
  ('Flower colour', 10, 'flower color', 'petal colour'), ('Seed shape', 15, 'pea shape', 'round or wrinkled', 'seed form'),
  ('Seed colour', 15, 'seed color', 'pea colour', 'yellow or green seeds'), ('Stem length', 20, 'plant height', 'height', 'tall or short', 'stem height'),
  ('Pod shape', 35, 'pod form'), ('Pod colour', 35, 'pod color'), ('Flower position', 45, 'flower location', 'axial or terminal'))
q('p070', 'Name a living species of hyena (family Hyaenidae).', ['mammals'],
  ('Spotted hyena', 5, 'laughing hyena', 'hyena', 'Crocuta crocuta'), ('Striped hyena', 20, 'Hyaena hyaena'),
  ('Brown hyena', 30, 'strandwolf', 'Parahyaena brunnea'), ('Aardwolf', 50, 'Proteles cristatus'))


q('p071', 'Name a fish in the salmon and trout genus Oncorhynchus.', ['fish'],
  ('Chinook salmon', 10, 'chinook', 'king salmon', 'Oncorhynchus tshawytscha'), ('Sockeye salmon', 10, 'sockeye', 'red salmon', 'kokanee', 'Oncorhynchus nerka'),
  ('Rainbow trout', 10, 'steelhead', 'rainbow', 'golden trout', 'redband trout', 'Oncorhynchus mykiss'), ('Coho salmon', 20, 'coho', 'silver salmon', 'Oncorhynchus kisutch'),
  ('Pink salmon', 25, 'humpback salmon', 'humpy', 'Oncorhynchus gorbuscha'), ('Chum salmon', 30, 'dog salmon', 'keta', 'Oncorhynchus keta'),
  ('Cutthroat trout', 40, 'cutthroat', 'Oncorhynchus clarkii'), ('Masu salmon', 55, 'cherry salmon', 'yamame', 'amago', 'Oncorhynchus masou'),
  ('Gila trout', 75, 'Oncorhynchus gilae'), ('Apache trout', 80, 'Oncorhynchus apache'), ('Mexican golden trout', 85, 'Oncorhynchus chrysogaster'),
  ('Biwa trout', 85, 'Oncorhynchus rhodurus'))
q('p072', 'Name a living species of pangolin.', ['mammals'],
  ('Chinese pangolin', 15, 'Manis pentadactyla'), ('Sunda pangolin', 25, 'malayan pangolin', 'javan pangolin', 'Manis javanica'),
  ('Indian pangolin', 25, 'thick tailed pangolin', 'Manis crassicaudata'), ('Giant pangolin', 30, 'Smutsia gigantea'),
  ('Ground pangolin', 35, 'temmincks pangolin', 'cape pangolin', 'Smutsia temminckii'), ('Philippine pangolin', 45, 'Manis culionensis'),
  ('White-bellied pangolin', 55, 'tree pangolin', 'Phataginus tricuspis'), ('Black-bellied pangolin', 60, 'long tailed pangolin', 'Phataginus tetradactyla'))
q('p073', 'Name a living species of tapir.', ['mammals'],
  ('South American tapir', 10, 'lowland tapir', 'brazilian tapir', 'Tapirus terrestris'), ('Malayan tapir', 15, 'asian tapir', 'Tapirus indicus'),
  ('Baird’s tapir', 30, 'bairds tapir', 'central american tapir', 'Tapirus bairdii'), ('Mountain tapir', 40, 'woolly tapir', 'andean tapir', 'Tapirus pinchaque'),
  ('Kabomani tapir', 85, 'little black tapir', 'Tapirus kabomani'))
q('p074', 'Name a school or university Charles Darwin studied at.', ['education'],
  ('University of Cambridge', 10, 'cambridge', 'christs college', 'christ s college cambridge'),
  ('University of Edinburgh', 20, 'edinburgh', 'edinburgh university'),
  ('Shrewsbury School', 55, 'shrewsbury'), ('Mr Case’s school', 90, 'case s school', 'mr cases school', 'unitarian chapel school'))
q('p075', 'Name a living species of sloth.', ['mammals'],
  ('Brown-throated sloth', 15, 'brown throated three toed sloth', 'three toed sloth', 'Bradypus variegatus'),
  ('Linnaeus’s two-toed sloth', 15, 'two toed sloth', 'southern two toed sloth', 'linnaeuss two toed sloth', 'Choloepus didactylus'),
  ('Hoffmann’s two-toed sloth', 30, 'hoffmanns two toed sloth', 'Choloepus hoffmanni'), ('Pale-throated sloth', 45, 'pale throated three toed sloth', 'Bradypus tridactylus'),
  ('Maned sloth', 55, 'maned three toed sloth', 'Bradypus torquatus'), ('Pygmy three-toed sloth', 60, 'pygmy sloth', 'Bradypus pygmaeus'))
q('p076', 'Name a living species of puffin.', ['birds'],
  ('Atlantic puffin', 5, 'common puffin', 'puffin', 'Fratercula arctica'), ('Tufted puffin', 30, 'Fratercula cirrhata'),
  ('Horned puffin', 35, 'Fratercula corniculata'))

# ---- Broader, easier prompts (added 20 Dec 2026 after feedback that Darwin was hard and zoology-heavy) ----
q('p201', 'Name a vegetable bred from the wild cabbage, Brassica oleracea.', ['plants'],
  ('Cabbage', 5, 'savoy', 'savoy cabbage', 'red cabbage', 'white cabbage', 'spring greens', 'sweetheart cabbage'), ('Broccoli', 5, 'calabrese', 'purple sprouting broccoli', 'tenderstem', 'broccolini'),
  ('Cauliflower', 5), ('Brussels sprouts', 10, 'brussels sprout', 'sprouts', 'sprout'), ('Kale', 10, 'curly kale', 'cavolo nero', 'lacinato kale', 'black kale'),
  ('Kohlrabi', 30), ('Collard greens', 35, 'collards', 'collard'), ('Romanesco', 45, 'romanesco broccoli'), ('Gai lan', 60, 'chinese broccoli', 'kai lan', 'chinese kale'),
  ('Wild cabbage', 70, 'sea cabbage'), ('Portuguese cabbage', 85, 'tronchuda'))
q('p202', 'Name a plant whose leaves, seeds or beans are used to make a caffeinated drink.', ['plants'],
  ('Coffee', 5, 'Coffea'), ('Tea', 5, 'Camellia sinensis', 'tea plant'), ('Cacao', 15, 'cocoa', 'chocolate', 'Theobroma cacao'),
  ('Yerba mate', 30, 'mate', 'Ilex paraguariensis'), ('Guarana', 40, 'Paullinia cupana'), ('Kola', 50, 'kola nut', 'cola', 'cola nut'),
  ('Guayusa', 80, 'Ilex guayusa'), ('Yaupon', 85, 'yaupon holly', 'Ilex vomitoria'))
q('p203', 'Name a cereal crop from the grass family, Poaceae.', ['plants'],
  ('Wheat', 5, 'bread wheat', 'durum', 'durum wheat'), ('Rice', 5), ('Maize', 5, 'corn', 'sweetcorn', 'sweet corn'), ('Barley', 10), ('Oats', 10, 'oat'),
  ('Rye', 20), ('Sorghum', 30, 'milo', 'jowar'), ('Millet', 30, 'pearl millet', 'finger millet', 'foxtail millet', 'proso millet', 'ragi'), ('Spelt', 40),
  ('Teff', 50, 'tef'), ('Triticale', 60), ('Emmer', 70, 'farro'), ('Einkorn', 75), ('Wild rice', 75, 'Zizania'), ('Fonio', 85))
q('p204', 'Name a food crop in the nightshade family, Solanaceae.', ['plants'],
  ('Potato', 5, 'potatoes'), ('Tomato', 5, 'tomatoes'), ('Chilli pepper', 10, 'chilli', 'chili', 'pepper', 'bell pepper', 'sweet pepper', 'capsicum', 'paprika', 'jalapeno', 'cayenne'),
  ('Aubergine', 15, 'eggplant', 'brinjal'), ('Goji berry', 45, 'goji', 'wolfberry'), ('Cape gooseberry', 50, 'physalis', 'goldenberry', 'golden berry'),
  ('Tomatillo', 50), ('Tamarillo', 65, 'tree tomato'), ('Pepino', 75, 'pepino dulce'), ('Naranjilla', 85, 'lulo'))
q('p205', 'Name one of the ten main cloud types (cloud genera).', ['earth'],
  ('Cumulus', 5), ('Cumulonimbus', 10, 'thundercloud'), ('Stratus', 10), ('Cirrus', 10), ('Nimbostratus', 25), ('Stratocumulus', 25),
  ('Altocumulus', 30), ('Altostratus', 30), ('Cirrostratus', 35), ('Cirrocumulus', 35))
q('p206', 'Name a layer of Earth’s atmosphere.', ['earth'],
  ('Troposphere', 5), ('Stratosphere', 5), ('Ozone layer', 15, 'ozone'), ('Mesosphere', 15), ('Thermosphere', 20), ('Exosphere', 25), ('Ionosphere', 30))
q('p207', 'Name one of the bases found in DNA or RNA.', ['science'],
  ('Adenine', 5, 'a'), ('Guanine', 10, 'g'), ('Cytosine', 10, 'c'), ('Thymine', 10, 't'), ('Uracil', 25, 'u'))
q('p208', 'Name a part of a plant or animal cell (an organelle or cell structure).', ['science'],
  ('Nucleus', 5), ('Mitochondrion', 5, 'mitochondria'), ('Chloroplast', 10, 'chloroplasts'), ('Cell membrane', 10, 'plasma membrane', 'membrane'),
  ('Cell wall', 15), ('Ribosome', 15, 'ribosomes'), ('Vacuole', 15), ('Cytoplasm', 15), ('Endoplasmic reticulum', 25, 'er', 'rough er', 'smooth er', 'rough endoplasmic reticulum'),
  ('Golgi apparatus', 25, 'golgi', 'golgi body'), ('Lysosome', 30, 'lysosomes'), ('Nucleolus', 45), ('Centriole', 45, 'centrosome'), ('Vesicle', 45),
  ('Cytoskeleton', 50), ('Peroxisome', 50), ('Plastid', 55, 'amyloplast', 'chromoplast'), ('Flagellum', 50, 'flagella', 'cilium', 'cilia'))
q('p219', 'Name a fruit from the citrus genus, Citrus (hybrids count).', ['plants'],
  ('Orange', 5, 'sweet orange', 'blood orange', 'navel orange', 'seville orange', 'bitter orange'), ('Lemon', 5), ('Lime', 5, 'key lime', 'persian lime', 'tahiti lime'),
  ('Grapefruit', 10), ('Mandarin', 10, 'tangerine', 'clementine', 'satsuma'), ('Pomelo', 30, 'pummelo', 'shaddock'), ('Kumquat', 35, 'cumquat'),
  ('Citron', 45, 'buddhas hand', 'etrog'), ('Yuzu', 40), ('Bergamot', 45, 'bergamot orange'), ('Tangelo', 50, 'ugli', 'ugli fruit', 'minneola'),
  ('Makrut lime', 55, 'kaffir lime'), ('Calamansi', 60, 'calamondin'), ('Finger lime', 65, 'caviar lime'), ('Sudachi', 80), ('Kabosu', 80), ('Sweet lime', 70, 'mosambi', 'limetta'))
q('p220', 'Name a part of a seed.', ['plants'],
  ('Seed coat', 5, 'testa', 'coat'), ('Embryo', 10), ('Cotyledon', 15, 'seed leaf', 'cotyledons'), ('Endosperm', 25), ('Radicle', 30, 'embryonic root'),
  ('Plumule', 35, 'embryonic shoot'), ('Hilum', 50), ('Micropyle', 55), ('Hypocotyl', 60), ('Epicotyl', 70))
q('p210', 'Name one of Africa’s “Big Five” game animals.', ['mammals'],
  ('Lion', 5), ('African elephant', 5, 'elephant'), ('Leopard', 10), ('Rhinoceros', 15, 'rhino', 'black rhino', 'white rhino'), ('African buffalo', 25, 'buffalo', 'cape buffalo'))
q('p211', 'Name one of the New 7 Wonders of Nature, chosen in 2011.', ['habitats'],
  ('Amazon rainforest', 5, 'amazon', 'the amazon'), ('Iguazu Falls', 15, 'iguacu falls', 'iguazu'), ('Table Mountain', 20), ('Ha Long Bay', 25, 'halong bay'),
  ('Komodo National Park', 25, 'komodo'), ('Jeju Island', 40, 'jeju'), ('Puerto Princesa Underground River', 55, 'puerto princesa subterranean river', 'puerto princesa'))
q('p212', 'Name one of the 18 main islands of the Galápagos.', ['islands', 'evolution'],
  ('Isabela', 5, 'albemarle'), ('Santa Cruz', 5, 'indefatigable'), ('San Cristóbal', 10, 'san cristobal', 'chatham'), ('Floreana', 20, 'charles', 'santa maria'),
  ('Fernandina', 20, 'narborough'), ('Española', 25, 'espanola', 'hood'), ('Santiago', 25, 'james', 'san salvador'), ('Genovesa', 35, 'tower'),
  ('Baltra', 35, 'south seymour'), ('Bartolomé', 40, 'bartolome', 'bartholomew'), ('Pinta', 40, 'abingdon'), ('North Seymour', 45, 'seymour norte'),
  ('Santa Fe', 45, 'barrington'), ('Darwin Island', 50, 'darwin', 'culpepper'), ('Marchena', 55, 'bindloe'), ('Rábida', 55, 'rabida', 'jervis'),
  ('Pinzón', 60, 'pinzon', 'duncan'), ('Wolf Island', 65, 'wolf', 'wenman'))
q('p213', 'Name the national flower or floral emblem of England, Scotland, Wales or Northern Ireland.', ['plants'],
  ('Thistle', 5, 'scottish thistle'), ('Rose', 5, 'tudor rose', 'english rose'), ('Daffodil', 10), ('Leek', 15), ('Shamrock', 20, 'clover'), ('Flax', 45))
q('p214', 'Name a type of fruit as botanists classify it.', ['plants'],
  ('Berry', 5), ('Nut', 10), ('Drupe', 15, 'stone fruit'), ('Legume', 20, 'pod'), ('Pome', 25), ('Capsule', 30), ('Aggregate fruit', 35, 'aggregate'),
  ('Multiple fruit', 40), ('Achene', 40), ('Samara', 45, 'key', 'winged seed'), ('Caryopsis', 55, 'grain'), ('Follicle', 55), ('Hesperidium', 60),
  ('Pepo', 60), ('Silique', 65), ('Syconium', 70))
q('p215', 'Name a museum on Exhibition Road in London.', ['museums'],
  ('Natural History Museum', 5, 'nhm', 'natural history'), ('Science Museum', 5), ('Victoria and Albert Museum', 10, 'v and a', 'v&a', 'v a', 'victoria and albert'))
q('p216', 'Name a culinary herb in the mint family, Lamiaceae.', ['plants'],
  ('Mint', 5, 'peppermint', 'spearmint'), ('Basil', 5), ('Rosemary', 10), ('Thyme', 10), ('Sage', 10), ('Oregano', 15, 'zaatar', 'za atar'),
  ('Lavender', 15), ('Marjoram', 25), ('Lemon balm', 30, 'melissa'), ('Savory', 45, 'summer savory', 'winter savory'), ('Hyssop', 50),
  ('Shiso', 55, 'perilla'), ('Chia', 60))
q('p217', 'Name one of the five kingdoms in Whittaker’s classification of life (1969).', ['classification'],
  ('Animalia', 5, 'animals'), ('Plantae', 5, 'plants'), ('Fungi', 10), ('Protista', 25, 'protists', 'Protoctista', 'protoctists'), ('Monera', 40, 'bacteria'))
q('p218', 'Name a gas that makes up more than 0.01% of dry air.', ['earth'],
  ('Nitrogen', 5), ('Oxygen', 5), ('Carbon dioxide', 15, 'co2'), ('Argon', 25))

# The variety rule reads 'tough' from themes; strip helper tags that are not real themes.
for p in P:
    p['themes'] = [t for t in p['themes'] if t != 'tough-no']
q('p077', 'Name a living species of pelican.', ['birds'],
  ('Great white pelican', 10, 'white pelican', 'eastern white pelican', 'rosy pelican', 'Pelecanus onocrotalus'),
  ('Brown pelican', 10, 'Pelecanus occidentalis'),
  ('American white pelican', 20, 'Pelecanus erythrorhynchos'),
  ('Australian pelican', 20, 'Pelecanus conspicillatus'),
  ('Dalmatian pelican', 35, 'Pelecanus crispus'),
  ('Pink-backed pelican', 50, 'pink backed pelican', 'Pelecanus rufescens'),
  ('Peruvian pelican', 55, 'Pelecanus thagus'),
  ('Spot-billed pelican', 60, 'spot billed pelican', 'grey pelican', 'Pelecanus philippensis'))
q('p078', 'Name a living species of swan in the genus Cygnus.', ['birds'],
  ('Mute swan', 5, 'Cygnus olor'),
  ('Black swan', 10, 'Cygnus atratus'),
  ('Whooper swan', 20, 'whooper', 'Cygnus cygnus'),
  ('Tundra swan', 30, 'bewicks swan', 'bewick s swan', 'whistling swan', 'Cygnus columbianus'),
  ('Trumpeter swan', 35, 'Cygnus buccinator'),
  ('Black-necked swan', 55, 'black necked swan', 'Cygnus melancoryphus'))
q('p079', 'Name a living species of diver, or loon (genus Gavia).', ['birds'],
  ('Great northern diver', 10, 'common loon', 'great northern loon', 'Gavia immer'),
  ('Red-throated diver', 15, 'red throated diver', 'red throated loon', 'Gavia stellata'),
  ('Black-throated diver', 20, 'black throated diver', 'black throated loon', 'arctic loon', 'arctic diver', 'Gavia arctica'),
  ('White-billed diver', 50, 'white billed diver', 'yellow billed loon', 'yellow billed diver', 'Gavia adamsii'),
  ('Pacific diver', 55, 'pacific loon', 'Gavia pacifica'))
q('p080', 'Name a species of moa, the extinct giant birds of New Zealand.', ['extinction', 'birds', 'tough'],
  ('South Island giant moa', 25, 'Dinornis robustus'),
  ('North Island giant moa', 30, 'Dinornis novaezealandiae'),
  ('Upland moa', 50, 'Megalapteryx didinus'),
  ('Little bush moa', 55, 'Anomalopteryx didiformis'),
  ('Eastern moa', 60, 'Emeus crassus'),
  ('Stout-legged moa', 65, 'stout legged moa', 'broad billed moa', 'coastal moa', 'Euryapteryx curtus'),
  ('Heavy-footed moa', 65, 'heavy footed moa', 'Pachyornis elephantopus'),
  ('Crested moa', 75, 'Pachyornis australis'),
  ('Mantell’s moa', 85, 'mantells moa', 'mantell s moa', 'Pachyornis geranoides'))
q('p081', 'Name a living species of venomous lizard in the genus Heloderma.', ['reptiles'],
  ('Gila monster', 5, 'Heloderma suspectum'),
  ('Mexican beaded lizard', 20, 'beaded lizard', 'Heloderma horridum'),
  ('Rio Fuerte beaded lizard', 75, 'Heloderma exasperatum'),
  ('Chiapan beaded lizard', 80, 'black beaded lizard', 'Heloderma alvarezi'),
  ('Guatemalan beaded lizard', 80, 'Heloderma charlesbogerti'))
q('p082', 'Name a living species of Galápagos land iguana (genus Conolophus).', ['reptiles', 'evolution'],
  ('Galápagos land iguana', 10, 'galapagos land iguana', 'common land iguana', 'Conolophus subcristatus'),
  ('Pink iguana', 45, 'pink land iguana', 'galapagos pink land iguana', 'rosada', 'Conolophus marthae'),
  ('Santa Fe land iguana', 55, 'barrington land iguana', 'Conolophus pallidus'))
q('p083', 'Name a living species of shark that feeds by filtering plankton.', ['fish', 'marine'],
  ('Whale shark', 5, 'Rhincodon typus'),
  ('Basking shark', 15, 'Cetorhinus maximus'),
  ('Megamouth shark', 45, 'megamouth', 'Megachasma pelagios'))
q('p084', 'Name a living species of sawfish.', ['fish', 'marine'],
  ('Smalltooth sawfish', 25, 'small tooth sawfish', 'Pristis pectinata'),
  ('Largetooth sawfish', 25, 'large tooth sawfish', 'freshwater sawfish', 'common sawfish', 'Pristis pristis', 'Pristis microdon', 'Pristis perotteti'),
  ('Green sawfish', 40, 'Pristis zijsron'),
  ('Dwarf sawfish', 50, 'Queensland sawfish', 'Pristis clavata'),
  ('Narrow sawfish', 55, 'knifetooth sawfish', 'pointed sawfish', 'Anoxypristis cuspidata'))
q('p085', 'Name a living species of electric eel (genus Electrophorus).', ['fish'],
  ('Electric eel', 10, 'Electrophorus electricus'),
  ('Volta’s electric eel', 60, 'voltas electric eel', 'volta s electric eel', 'Electrophorus voltai'),
  ('Vari’s electric eel', 70, 'varis electric eel', 'vari s electric eel', 'Electrophorus varii'))
q('p086', 'Name a class of cnidarians, the phylum of corals and jellyfish (scientific or common name).', ['marine', 'classification'],
  ('Anthozoa', 10, 'anthozoans', 'corals and sea anemones', 'corals', 'sea anemones', 'Hexacorallia', 'hexacorals', 'stony corals', 'Octocorallia', 'octocorals', 'soft corals', 'sea fans', 'sea pens'),
  ('Scyphozoa', 15, 'scyphozoans', 'true jellyfish', 'jellyfish'),
  ('Hydrozoa', 20, 'hydrozoans', 'hydroids', 'hydras', 'hydra'),
  ('Cubozoa', 25, 'cubozoans', 'box jellyfish', 'box jellies'),
  ('Staurozoa', 55, 'staurozoans', 'stalked jellyfish'),
  ('Myxozoa', 75, 'myxozoans', 'myxosporea', 'malacosporea'),
  ('Polypodiozoa', 90, 'polypodium'))
q('p087', 'Name a living class of echinoderms (scientific or common name).', ['invertebrates', 'marine'],
  ('Asteroidea', 5, 'starfish', 'sea stars', 'asteroids'),
  ('Echinoidea', 10, 'sea urchins', 'urchins', 'sand dollars', 'echinoids'),
  ('Holothuroidea', 20, 'sea cucumbers', 'holothurians'),
  ('Ophiuroidea', 30, 'brittle stars', 'brittlestars', 'basket stars', 'ophiuroids'),
  ('Crinoidea', 35, 'sea lilies', 'feather stars', 'crinoids'))
q('p088', 'Name an ocean trench whose deepest point lies more than 10,000 metres below sea level.', ['marine', 'records'],
  ('Mariana Trench', 5, 'marianas trench', 'mariana', 'challenger deep'),
  ('Tonga Trench', 40, 'tonga', 'horizon deep'),
  ('Philippine Trench', 50, 'philippine', 'philippines trench', 'mindanao trench', 'galathea deep', 'emden deep'),
  ('Kermadec Trench', 55, 'kermadec', 'scholl deep'))
q('p089', 'Name a living species of giant clam (genera Tridacna and Hippopus).', ['invertebrates', 'marine', 'tough'],
  ('Giant clam', 10, 'Tridacna gigas'),
  ('Small giant clam', 35, 'elongate giant clam', 'maxima clam', 'Tridacna maxima'),
  ('Fluted giant clam', 40, 'scaly clam', 'scaly giant clam', 'Tridacna squamosa'),
  ('Smooth giant clam', 45, 'derasa clam', 'southern giant clam', 'Tridacna derasa'),
  ('Crocus clam', 45, 'boring clam', 'crocea clam', 'Tridacna crocea'),
  ('Bear paw clam', 50, 'bear s paw clam', 'bears paw clam', 'horse s hoof clam', 'strawberry clam', 'Hippopus hippopus'),
  ('China clam', 70, 'Hippopus porcellanus'),
  ('Noah’s giant clam', 75, 'noahs giant clam', 'noah s giant clam', 'Tridacna noae'),
  ('Devil clam', 80, 'tevoro clam', 'Tridacna mbalavuana', 'Tridacna tevoroa'),
  ('Red Sea giant clam', 85, 'red sea fluted clam', 'Tridacna squamosina', 'Tridacna costata'),
  ('Tridacna rosewateri', 90, 'rosewaters clam', 'rosewater s giant clam', 'Tridacna lorenzi'),
  ('Tridacna elongatissima', 90))
q('p090', 'Name a living species of fur seal.', ['marine', 'mammals'],
  ('Antarctic fur seal', 15, 'Arctocephalus gazella'),
  ('Northern fur seal', 20, 'Callorhinus ursinus'),
  ('Brown fur seal', 20, 'cape fur seal', 'australian fur seal', 'south african fur seal', 'Arctocephalus pusillus'),
  ('New Zealand fur seal', 25, 'long nosed fur seal', 'australasian fur seal', 'kekeno', 'Arctocephalus forsteri'),
  ('Galápagos fur seal', 30, 'galapagos fur seal', 'Arctocephalus galapagoensis'),
  ('South American fur seal', 35, 'Arctocephalus australis'),
  ('Subantarctic fur seal', 45, 'sub antarctic fur seal', 'amsterdam island fur seal', 'Arctocephalus tropicalis'),
  ('Guadalupe fur seal', 55, 'Arctocephalus townsendi'),
  ('Juan Fernández fur seal', 60, 'juan fernandez fur seal', 'Arctocephalus philippii'))
q('p091', 'Name a class of plant hormones.', ['plants', 'science'],
  ('Auxins', 10, 'auxin', 'indole acetic acid', 'iaa'),
  ('Ethylene', 15, 'ethene'),
  ('Gibberellins', 20, 'gibberellin', 'gibberellic acid'),
  ('Cytokinins', 25, 'cytokinin'),
  ('Abscisic acid', 30, 'aba', 'abscisin'),
  ('Jasmonates', 55, 'jasmonate', 'jasmonic acid'),
  ('Salicylic acid', 55, 'salicylate', 'salicylates'),
  ('Brassinosteroids', 65, 'brassinosteroid', 'brassinolide'),
  ('Strigolactones', 75, 'strigolactone'))
q('p092', 'Name one of the three conifers native to Scotland.', ['plants'],
  ('Scots pine', 5, 'scotch pine', 'Pinus sylvestris', 'pine'),
  ('Juniper', 30, 'common juniper', 'Juniperus communis'),
  ('Yew', 35, 'common yew', 'european yew', 'english yew', 'Taxus baccata'))
q('p093', 'Name a part of a mushroom or of the fungus that grows it.', ['fungi'],
  ('Cap', 5, 'pileus'), ('Stem', 5, 'stipe', 'stalk'), ('Gills', 10, 'lamellae', 'gill', 'lamella'),
  ('Spores', 15, 'spore'), ('Mycelium', 20, 'mycelia'), ('Ring', 30, 'annulus'),
  ('Hyphae', 35, 'hypha'), ('Pores', 40, 'tubes', 'pore'), ('Volva', 50, 'cup', 'sac'),
  ('Universal veil', 60), ('Partial veil', 60, 'veil'), ('Cortina', 75), ('Teeth', 70, 'spines'))
q('p094', 'Name a mechanism that changes allele frequencies in a population (a force of evolution).', ['evolution'],
  ('Natural selection', 5, 'selection', 'survival of the fittest'),
  ('Mutation', 15, 'mutations'),
  ('Genetic drift', 25, 'drift', 'random drift'),
  ('Gene flow', 35, 'migration', 'gene migration'),
  ('Sexual selection', 40),
  ('Non-random mating', 55, 'non random mating', 'nonrandom mating', 'assortative mating', 'inbreeding'))
q('p095', 'Name a hominin genus other than Homo.', ['fossils', 'evolution'],
  ('Australopithecus', 5, 'australopiths', 'australopithecines'),
  ('Paranthropus', 30, 'robust australopithecines'),
  ('Ardipithecus', 40, 'ardi'),
  ('Sahelanthropus', 55, 'toumai'),
  ('Orrorin', 65, 'millennium man'),
  ('Kenyanthropus', 75))
q('p096', 'Name a group of microfossils used to work out the age of rocks or past climates.', ['fossils', 'science'],
  ('Foraminifera', 10, 'forams', 'foraminiferans', 'fusulinids'),
  ('Pollen and spores', 20, 'pollen', 'spores', 'palynomorphs'),
  ('Diatoms', 25, 'diatom'),
  ('Radiolarians', 30, 'radiolaria', 'radiolarian'),
  ('Coccolithophores', 35, 'coccoliths', 'calcareous nannofossils', 'nannofossils', 'nannoplankton'),
  ('Ostracods', 40, 'ostracoda', 'seed shrimp'),
  ('Conodonts', 45, 'conodont'),
  ('Dinoflagellate cysts', 50, 'dinoflagellates', 'dinocysts'),
  ('Acritarchs', 70, 'acritarch'),
  ('Chitinozoans', 80, 'chitinozoa'),
  ('Silicoflagellates', 85), ('Calpionellids', 90))
q('p097', 'Name a member of the X Club, the dining club of Darwin’s supporters founded in 1864.', ['naturalists', 'science'],
  ('Thomas Henry Huxley', 5, 'thomas huxley', 'huxley', 't h huxley'),
  ('Joseph Dalton Hooker', 15, 'joseph hooker', 'hooker'),
  ('Herbert Spencer', 30, 'spencer'),
  ('John Tyndall', 40, 'tyndall'),
  ('John Lubbock', 45, 'lubbock', 'lord avebury'),
  ('George Busk', 70, 'busk'),
  ('Edward Frankland', 70, 'frankland'),
  ('William Spottiswoode', 85, 'spottiswoode'),
  ('Thomas Archer Hirst', 85, 'hirst', 't a hirst'))
q('p098', 'Name a book by Rachel Carson.', ['naturalists'],
  ('Silent Spring', 5),
  ('The Sea Around Us', 30, 'sea around us'),
  ('The Edge of the Sea', 50, 'edge of the sea'),
  ('Under the Sea-Wind', 55, 'under the sea wind'),
  ('The Sense of Wonder', 65, 'sense of wonder', 'help your child to wonder'),
  ('Lost Woods', 85, 'lost woods the discovered writing of rachel carson'))
q('p099', 'Name a member of Roald Amundsen’s party that reached the South Pole on 14 December 1911.', ['expeditions'],
  ('Roald Amundsen', 5, 'amundsen'),
  ('Olav Bjaaland', 60, 'bjaaland', 'olav bjåland'),
  ('Oscar Wisting', 65, 'wisting'),
  ('Helmer Hanssen', 70, 'hanssen', 'helmer hansen', 'hansen'),
  ('Sverre Hassel', 75, 'hassel'))
q('p100', 'Name a member of Captain Scott’s polar party that reached the South Pole in January 1912.', ['expeditions'],
  ('Robert Falcon Scott', 5, 'scott', 'captain scott', 'robert scott'),
  ('Lawrence Oates', 20, 'oates', 'captain oates', 'titus oates'),
  ('Edward Wilson', 40, 'wilson', 'bill wilson', 'edward adrian wilson'),
  ('Henry Bowers', 50, 'bowers', 'birdie bowers', 'henry robertson bowers'),
  ('Edgar Evans', 55, 'evans', 'taff evans', 'petty officer evans'))
q('p101', 'Name a crewed submersible that reached the bottom of Challenger Deep, 1960–2025.', ['expeditions', 'marine'],
  ('Trieste', 15, 'bathyscaphe trieste'),
  ('Deepsea Challenger', 25, 'deep sea challenger', 'deepsea challenge'),
  ('Limiting Factor', 55, 'dsv limiting factor', 'bakunawa', 'triton 36000'),
  ('Fendouzhe', 65, 'striver', 'fen dou zhe'))
q('p102', 'Name a city that received the Carnegie Diplodocus skeleton or one of its casts, 1905–1934.', ['museums', 'fossils'],
  ('Pittsburgh', 10),
  ('London', 5),
  ('Paris', 30), ('Berlin', 30), ('Vienna', 40), ('Madrid', 50), ('Bologna', 60),
  ('St Petersburg', 60, 'saint petersburg', 'st. petersburg', 'moscow'),
  ('Mexico City', 60), ('La Plata', 70), ('Munich', 75, 'münchen', 'munchen'))
q('p103', 'Name a layer of a tropical rainforest.', ['habitats'],
  ('Canopy', 5, 'canopy layer'),
  ('Forest floor', 15, 'floor', 'ground layer'),
  ('Understorey', 20, 'understory', 'understorey layer', 'shrub layer'),
  ('Emergent layer', 35, 'emergent', 'emergents', 'emergent layer'))
q('p104', 'Name a family of living ruminants (scientific or common name).', ['mammals', 'classification'],
  ('Bovidae', 5, 'bovids', 'cattle', 'antelopes', 'cattle and antelopes'),
  ('Cervidae', 10, 'deer', 'cervids'),
  ('Giraffidae', 15, 'giraffids', 'giraffes', 'giraffe and okapi'),
  ('Antilocapridae', 50, 'pronghorn', 'pronghorns'),
  ('Moschidae', 55, 'musk deer'),
  ('Tragulidae', 65, 'chevrotains', 'mouse deer', 'mousedeer'))
q('p105', 'Name a kind of mimicry named after a person.', ['behaviour', 'naturalists', 'tough'],
  ('Batesian mimicry', 5, 'batesian', 'bates'),
  ('Müllerian mimicry', 10, 'mullerian', 'müllerian', 'mullerian mimicry', 'muller'),
  ('Peckhamian mimicry', 60, 'peckhamian'),
  ('Wasmannian mimicry', 70, 'wasmannian'),
  ('Mertensian mimicry', 70, 'mertensian', 'emsleyan', 'emsleyan mimicry'),
  ('Vavilovian mimicry', 70, 'vavilovian'),
  ('Pouyannian mimicry', 80, 'pouyannian'),
  ('Kirbyan mimicry', 85, 'kirbyan'),
  ('Bakerian mimicry', 85, 'bakerian'),
  ('Dodsonian mimicry', 85, 'dodsonian'),
  ('Gilbertian mimicry', 85, 'gilbertian'),
  ('Browerian mimicry', 90, 'browerian'))
q('p106', 'Name one of Niko Tinbergen’s four questions about animal behaviour.', ['behaviour', 'science'],
  ('Function', 25, 'adaptation', 'survival value', 'adaptive value'),
  ('Causation', 30, 'mechanism', 'proximate causation', 'causes'),
  ('Evolution', 30, 'phylogeny', 'evolutionary history'),
  ('Development', 35, 'ontogeny', 'ontogenesis'))
q('p107', 'Name a series David Attenborough narrated or presented with “Planet” in its title, 2001–2025.', ['media'],
  ('Planet Earth', 5), ('The Blue Planet', 10, 'blue planet'), ('Frozen Planet', 15),
  ('Planet Earth II', 20, 'planet earth 2'), ('Blue Planet II', 20, 'blue planet 2'),
  ('Our Planet', 25), ('Seven Worlds, One Planet', 40, 'seven worlds one planet'),
  ('The Green Planet', 40, 'green planet'), ('Frozen Planet II', 40, 'frozen planet 2'),
  ('Planet Earth III', 40, 'planet earth 3'), ('A Perfect Planet', 50, 'perfect planet'),
  ('Prehistoric Planet', 50), ('Our Planet II', 55, 'our planet 2'),
  ('The Earthshot Prize: Repairing Our Planet', 85, 'repairing our planet', 'earthshot prize repairing our planet'))
q('p108', 'Name a living class of sponges (scientific or common name).', ['invertebrates', 'classification', 'tough'],
  ('Demospongiae', 25, 'demosponges', 'demosponge'),
  ('Hexactinellida', 35, 'glass sponges', 'glass sponge', 'hexactinellids'),
  ('Calcarea', 40, 'calcareous sponges', 'calcareous sponge', 'calcisponges'),
  ('Homoscleromorpha', 75, 'homoscleromorphs'))
q('p109', 'Name a scientist who shared the 1962 Nobel Prize for the structure of DNA.', ['science'],
  ('Francis Crick', 5, 'crick'), ('James Watson', 5, 'watson'), ('Maurice Wilkins', 30, 'wilkins'))

q('p110', 'Name a living species of skua (genus Stercorarius).', ['birds'],
  ('Great skua', 10, 'bonxie', 'Stercorarius skua'),
  ('Arctic skua', 15, 'parasitic jaeger', 'parasitic skua', 'Stercorarius parasiticus'),
  ('Pomarine skua', 35, 'pomarine jaeger', 'Stercorarius pomarinus'),
  ('Long-tailed skua', 35, 'long tailed skua', 'long tailed jaeger', 'Stercorarius longicaudus'),
  ('South polar skua', 45, 'antarctic skua', 'mccormicks skua', 'Stercorarius maccormicki'),
  ('Brown skua', 55, 'subantarctic skua', 'tristan skua', 'Stercorarius antarcticus'),
  ('Chilean skua', 70, 'Stercorarius chilensis'))
M = []  # map rounds
def mp(id, map, text, themes, ll=None, name=None, countries=None, view=None):
    m = {'id': id, 'map': map, 'q': text, 'themes': themes}
    if ll: m['ll'] = ll; m['name'] = name
    if countries: m['countries'] = countries
    if view: m['view'] = view
    M.append(m)

mp('m01', 'asia', 'Pin any country where wild snow leopards live.', ['mammals'], countries={'China': 5, 'Nepal': 10, 'India': 15, 'Mongolia': 25, 'Bhutan': 35, 'Pakistan': 35, 'Afghanistan': 45, 'Kyrgyzstan': 50, 'Tajikistan': 55, 'Russia': 60, 'Kazakhstan': 65, 'Uzbekistan': 80})
mp('m02', 'europe', 'Drop a pin on Down House, Darwin’s home for forty years.', ['naturalists'], ll=[51.331, 0.053], name='Down House, Kent')
mp('m03', 'americas', 'Pin any country that holds part of the Amazon rainforest.', ['habitats'], countries={'Brazil': 5, 'Peru': 10, 'Colombia': 15, 'Bolivia': 25, 'Ecuador': 25, 'Venezuela': 35, 'Guyana': 50, 'Suriname': 55, 'France': 70})
mp('m04', 'africa', 'Drop a pin on Olduvai Gorge, the “Cradle of Mankind”.', ['evolution'], ll=[-2.993, 35.352], name='Olduvai Gorge, Tanzania')
mp('m05', 'world', 'Pin any country where wild polar bears live.', ['mammals'], countries={'Canada': 5, 'Greenland': 15, 'Russia': 20, 'United States': 25, 'Norway': 35})
mp('m06', 'americas', 'Drop a pin on the Burgess Shale fossil site.', ['fossils'], ll=[51.43, -116.47], name='Burgess Shale, Canada')
mp('m07', 'africa', 'Pin any country where wild mountain gorillas live.', ['mammals'], countries={'Rwanda': 10, 'Uganda': 20, 'DR Congo': 30})
mp('m08', 'oceania', 'Drop a pin on Komodo, home island of the Komodo dragon.', ['reptiles'], ll=[-8.55, 119.49], name='Komodo, Indonesia')
mp('m09', 'world', 'Pin any present-day country where Darwin went ashore on the Beagle voyage, other than England.', ['naturalists', 'expeditions'], countries={'Ecuador': 5, 'Brazil': 15, 'Argentina': 15, 'Chile': 20, 'Australia': 25, 'New Zealand': 35, 'South Africa': 40, 'Peru': 45, 'Uruguay': 50, 'Cape Verde': 60, 'Mauritius': 65, 'France': 70, 'Portugal': 75, 'Saint Helena': 80})
mp('m10', 'europe', 'Drop a pin on the Messel Pit fossil site.', ['fossils'], ll=[49.917, 8.757], name='Messel Pit, Germany')
mp('m11', 'oceania', 'Pin any country where a kangaroo or tree-kangaroo is native.', ['mammals'], countries={'Australia': 5, 'Papua New Guinea': 40, 'Indonesia': 70})
mp('m12', 'africa', 'Drop a pin on the Okavango Delta.', ['habitats'], ll=[-19.3, 22.9], name='Okavango Delta, Botswana')
mp('m13', 'world', 'Pin any one of the 17 “megadiverse” countries named by Conservation International.', ['records'], countries={'Brazil': 5, 'Australia': 10, 'Indonesia': 10, 'Madagascar': 15, 'Colombia': 15, 'Mexico': 20, 'Ecuador': 20, 'Peru': 20, 'China': 25, 'India': 25, 'United States': 30, 'Papua New Guinea': 35, 'Malaysia': 40, 'Philippines': 40, 'South Africa': 40, 'Venezuela': 45, 'DR Congo': 45})
mp('m14', 'asia', 'Drop a pin on Lake Baikal, the world’s deepest lake.', ['habitats'], ll=[53.5, 108.0], name='Lake Baikal, Russia')
mp('m15', 'africa', 'Pin any country with a shore on Lake Victoria.', ['habitats'], countries={'Tanzania': 10, 'Uganda': 10, 'Kenya': 15})
mp('m16', 'europe', 'Drop a pin on Uppsala, where Linnaeus taught and kept his garden.', ['naturalists'], ll=[59.858, 17.639], name='Uppsala, Sweden')
mp('m17', 'oceania', 'Pin any one of the six countries of the Coral Triangle.', ['marine'], countries={'Indonesia': 5, 'Philippines': 10, 'Papua New Guinea': 15, 'Malaysia': 20, 'Solomon Islands': 35, 'Timor-Leste': 45})
mp('m18', 'americas', 'Drop a pin on the Galápagos Islands, Darwin’s laboratory of evolution.', ['evolution'], ll=[-0.69, -90.33], name='Santa Cruz, Galápagos, Ecuador')
mp('m19', 'europe', 'Drop a pin on Siccar Point, where James Hutton saw his famous unconformity.', ['science'], ll=[55.9316, -2.3012], name='Siccar Point, Berwickshire')
mp('m20', 'africa', 'Pin any country where wild chimpanzees still live.', ['mammals'], countries={'DR Congo': 5, 'Tanzania': 10, 'Uganda': 10, 'Cameroon': 15, 'Gabon': 15, 'Republic of the Congo': 20, 'Côte d\'Ivoire': 20, 'Guinea': 25, 'Rwanda': 25, 'Sierra Leone': 30, 'Liberia': 30, 'Nigeria': 30, 'Central African Republic': 35, 'Equatorial Guinea': 40, 'Senegal': 40, 'Ghana': 45, 'Burundi': 45, 'Guinea-Bissau': 50, 'Mali': 55, 'Angola': 60, 'South Sudan': 60})
mp('m21', 'asia', 'Drop a pin on the Sundarbans, the world’s largest mangrove forest.', ['habitats'], ll=[21.95, 89.18], name='Sundarbans, Bangladesh')
mp('m22', 'oceania', 'Drop a pin on Hamelin Pool, home of living stromatolites.', ['fossils'], ll=[-26.4003, 114.1592], name='Hamelin Pool, Shark Bay, Western Australia')
mp('m23', 'americas', 'Pin any country where the resplendent quetzal lives in the wild.', ['birds'], countries={'Guatemala': 5, 'Costa Rica': 10, 'Mexico': 20, 'Honduras': 25, 'Panama': 30, 'Nicaragua': 35, 'El Salvador': 40})

mp('m24', 'world', 'Pin any country where reindeer or caribou are native.', ['mammals', 'christmas'], countries={'Canada': 5, 'Russia': 10, 'United States': 15, 'Norway': 15, 'Greenland': 20, 'Finland': 25, 'Mongolia': 60, 'China': 70})
mp('m25', 'africa', 'Pin any one of the 11 countries of the Nile basin.', ['habitats'], countries={'Egypt': 5, 'Sudan': 10, 'Ethiopia': 15, 'Uganda': 15, 'South Sudan': 20, 'Kenya': 30, 'Tanzania': 30, 'Rwanda': 40, 'Burundi': 45, 'DR Congo': 50, 'Eritrea': 60})
mp('m26', 'world', 'Pin any country with land inside the Arctic Circle.', ['earth'], countries={'Russia': 5, 'Norway': 5, 'Canada': 10, 'Greenland': 15, 'Sweden': 20, 'Finland': 20, 'United States': 25, 'Iceland': 70})
mp('m27', 'europe', 'Drop a pin on Kew Gardens.', ['plants'], ll=[51.4787, -0.2956], name='Kew Gardens, London')
mp('m28', 'americas', 'Drop a pin on Yellowstone, the world’s first national park.', ['habitats'], ll=[44.6, -110.5], name='Yellowstone, United States')
mp('m29', 'africa', 'Drop a pin on the Serengeti.', ['habitats'], ll=[-2.33, 34.83], name='Serengeti, Tanzania')

R = []  # mysteries: clues hardest first
def my(id, name, kind, al, *clues): R.append({'id': id, 'name': name, 'kind': kind, 'al': list(al), 'clues': list(clues)})

my('r01', 'Alfred Russel Wallace', 'naturalist', ['wallace', 'alfred wallace', 'a r wallace'],
   'Lost almost his whole collection when his ship burned and sank in 1852.',
   'Spent eight years collecting in the Malay Archipelago.',
   'A line dividing Asian and Australian fauna is named after him.',
   'Sent Darwin a letter from Ternate in 1858 that hurried along the Origin of Species.',
   'Co-discoverer of evolution by natural selection.')
my('r02', 'Coelacanth', 'species', ['coelacanths', 'latimeria', 'latimeria chalumnae', 'west indian ocean coelacanth', 'indonesian coelacanth'],
   'Its notochord stays a fluid-filled tube for life.',
   'A second species was found in an Indonesian fish market in 1997.',
   'Marjorie Courtenay-Latimer spotted one in a trawler’s catch in 1938.',
   'A lobe-finned fish once thought to have died out 66 million years ago.',
   'The most famous “living fossil”, rediscovered off South Africa.')
my('r03', 'Dippy', 'specimen', ['dippy the dinosaur', 'diplodocus', 'diplodocus carnegii', 'dippy the diplodocus'],
   'Andrew Carnegie sent copies to the rulers of several countries.',
   'The original is in a museum in Pittsburgh.',
   'A London copy toured England, Scotland, Wales and Northern Ireland from 2018.',
   'Stood in the Hintze Hall of London’s Natural History Museum until 2017.',
   'A plaster cast of a long-necked sauropod, Diplodocus carnegii.')
my('r04', 'Maria Sibylla Merian', 'naturalist', ['merian', 'maria merian', 'sibylla merian'],
   'Born in Frankfurt in 1647 to an engraver’s family.',
   'Sailed to Surinam with her daughter in 1699 to study insects.',
   'Published Metamorphosis insectorum Surinamensium in 1705.',
   'Showed that caterpillars and butterflies were one animal, and drew their host plants.',
   'German-born naturalist and artist who once featured on the 500 Deutsche Mark note.')
my('r05', 'Challenger expedition', 'expedition', ['hms challenger', 'challenger', 'the challenger expedition'],
   'Its scientific report filled 50 volumes, the last published in 1895.',
   'Charles Wyville Thomson was its chief scientist.',
   'Took a sounding of more than 8 km in the Mariana Trench.',
   'Sailed round the world from 1872 to 1876.',
   'A Royal Navy corvette that founded the science of oceanography.')
my('r06', 'Thylacine', 'species', ['tasmanian tiger', 'tasmanian wolf', 'thylacinus cynocephalus'],
   'Could open its jaws unusually wide.',
   'Disappeared from mainland Australia about 3,000 years ago.',
   'Its last known individual, often called Benjamin, died in Hobart Zoo in 1936.',
   'A striped marsupial predator.',
   'Also called the Tasmanian tiger.')
my('r07', 'Sue', 'specimen', ['sue the t rex', 'sue the trex', 'fmnh pr 2081', 'sue tyrannosaurus'],
   'Catalogue number FMNH PR 2081.',
   'Sold at auction at Sotheby’s in 1997 for more than 8 million US dollars.',
   'Found in South Dakota in 1990 by Sue Hendrickson.',
   'On show at the Field Museum in Chicago.',
   'One of the largest and most complete Tyrannosaurus rex skeletons.')
my('r08', 'Carl Linnaeus', 'naturalist', ['linnaeus', 'carl von linne', 'carl von linné', 'linne', 'carolus linnaeus'],
   'Travelled through Lapland in 1732 and wrote it up as Flora Lapponica.',
   'Professor of medicine and botany at Uppsala.',
   'His Species Plantarum of 1753 is the starting point for naming plants.',
   'Published Systema Naturae, first in 1735.',
   'The father of modern taxonomy, who popularised two-part scientific names.')
my('r09', 'Dodo', 'species', ['raphus cucullatus', 'dodos', 'the dodo'],
   'Its closest living relative is the Nicobar pigeon.',
   'Dutch sailors first described it in 1598.',
   'Oxford’s Museum of Natural History has the only surviving soft tissue, a head and a foot.',
   'A large flightless bird of Mauritius, gone before the end of the 1600s.',
   'A byword for extinction, and a character in Alice’s Adventures in Wonderland.')
my('r10', 'Lucy', 'specimen', ['al 288 1', 'al 288-1', 'dinkinesh', 'australopithecus afarensis'],
   'Catalogue number AL 288-1.',
   'Known in Amharic as Dinkinesh, “you are marvellous”.',
   'Found at Hadar, Ethiopia, in 1974 by Donald Johanson’s team.',
   'Named after a Beatles song played at the camp that night.',
   'A 3.2-million-year-old Australopithecus afarensis skeleton.')
my('r11', 'David Attenborough', 'naturalist', ['attenborough', 'sir david attenborough', 'david attenborough'],
   'Was controller of BBC Two in the 1960s and brought colour television to it.',
   'His first big series, Zoo Quest, began in 1954.',
   'An echidna, a pitcher plant and a plesiosaur are among the species named after him.',
   'Presented Life on Earth, The Blue Planet and Planet Earth.',
   'The voice of the world’s best-known nature documentaries, born in 1926.')
my('r12', 'Axolotl', 'species', ['ambystoma mexicanum', 'mexican walking fish', 'axolotls'],
   'Its genome is about ten times the size of ours.',
   'Can regrow limbs, parts of its heart and even its spinal cord.',
   'Keeps its larval gills for life, a trait called neoteny.',
   'Wild ones survive only in the canals of Xochimilco, Mexico City.',
   'A smiling pink-gilled salamander, often called a Mexican walking fish.')
my('r13', 'Lewis and Clark Expedition', 'expedition', ['lewis and clark', 'corps of discovery', 'lewis & clark'],
   'Described more than 170 plants and over 120 animals new to science.',
   'A Shoshone woman, Sacagawea, travelled with them as an interpreter.',
   'Sent by President Jefferson after the Louisiana Purchase.',
   'Crossed North America to the Pacific and back between 1804 and 1806.',
   'Officially the Corps of Discovery.')
my('r14', 'Hope the blue whale', 'specimen', ['hope', 'hope the whale', 'blue whale skeleton', 'hope blue whale'],
   'Stranded in Wexford Harbour, Ireland, in 1891.',
   'Bought by the museum for £250.',
   'Hung in the Mammals Hall for decades with a life-size model beneath it.',
   'Took the place of Dippy in the Hintze Hall in 2017.',
   'A 25-metre skeleton diving from the ceiling of London’s Natural History Museum.')
my('r15', 'Mary Anning', 'naturalist', ['anning', 'mary anning'],
   'The Geological Society would not admit her; it took no women until 1908.',
   'Found the first pterosaur skeleton discovered outside Germany, in 1828.',
   'Found the first complete plesiosaur skeleton in 1823.',
   'As a girl, with her brother Joseph, dug out an ichthyosaur skeleton in 1811–12.',
   'Fossil hunter of Lyme Regis, often linked to the tongue-twister “she sells seashells”.')
my('r16', 'Dolly the sheep', 'specimen', ['dolly', 'dolly sheep'],
   'Named after a famous country singer.',
   'Put down in 2003 with lung disease, aged six.',
   'Created by Ian Wilmut and Keith Campbell’s team at the Roslin Institute near Edinburgh.',
   'Born on 5 July 1996, the first mammal cloned from an adult cell.',
   'A Finn Dorset ewe, now stuffed and on show at the National Museum of Scotland.')
my('r17', 'John Muir', 'naturalist', ['muir'],
   'In 1867 he walked a thousand miles from Indiana to the Gulf of Mexico.',
   'His family emigrated from Scotland to Wisconsin in 1849.',
   'Co-founded the Sierra Club in 1892 and was its first president.',
   'Campaigned for Yosemite and is called the father of America’s national parks.',
   'Born in Dunbar in 1838; a long-distance path across Scotland bears his name.')
my('r18', 'Giant squid', 'species', ['architeuthis', 'architeuthis dux', 'giant squids'],
   'An 8.62-metre specimen nicknamed Archie, caught off the Falklands in 2004, is kept in London.',
   'First photographed alive in the wild in 2004 by Tsunemi Kubodera and Kyoichi Mori.',
   'First filmed in its deep-sea home in 2012 off Japan’s Ogasawara Islands.',
   'Has some of the largest eyes in the animal kingdom.',
   'Architeuthis dux, the likely source of kraken legends.')
my('r19', 'Okapi', 'species', ['okapia johnstoni', 'okapis', 'forest giraffe'],
   'Harry Johnston sent a skin and skull to London, and it was described in 1901.',
   'A World Heritage reserve named after it lies in the Ituri Forest.',
   'Lives wild only in DR Congo, and appears on its banknotes.',
   'Uses a long tongue to strip leaves and even clean its ears.',
   'Has a zebra-striped rump but is the giraffe’s only living relative.')
my('r20', 'Archaeopteryx', 'species', ['archaeopteryx lithographica', 'urvogel'],
   'The Field Museum in Chicago put a newly acquired specimen on show in 2024.',
   'Its Berlin specimen, found in the 1870s, is the most complete.',
   'Its London specimen was bought by the museum then in Bloomsbury in 1862, soon after On the Origin of Species.',
   'Found in the Late Jurassic limestone of Solnhofen, Bavaria, about 150 million years old.',
   'A feathered dinosaur with teeth and a bony tail, long called the first bird.')
my('r21', 'Imperial Trans-Antarctic Expedition', 'expedition', ['endurance expedition', 'shackleton expedition', 'shackletons expedition', 'endurance', 'imperial trans antarctic expedition'],
   'Its ship’s wreck was found in 2022, about 3,000 metres down in the Weddell Sea.',
   'Frank Hurley photographed it; three of its Ross Sea party died.',
   'Its crew camped on the sea ice, then reached Elephant Island in April 1916.',
   'Its leader sailed the lifeboat James Caird about 800 miles to South Georgia for help.',
   'Ernest Shackleton’s 1914–17 attempt to cross Antarctica, whose ship Endurance was crushed by ice.')

root = pathlib.Path(__file__).resolve().parent.parent
out = root / 'bank.json'
old = json.loads(out.read_text()) if out.exists() else {}
bank = {'prompts': P, 'maps': M, 'mysteries': R, 'frozen': old.get('frozen', [])}
out.write_text(json.dumps(bank, ensure_ascii=False, indent=1))
print(len(P), 'prompts,', len(M), 'maps,', len(R), 'mysteries,', len(bank['frozen']), 'frozen stages')
