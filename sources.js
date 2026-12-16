/**
 * sources.js
 * Dedicated Trusted Source Registry & Sector Query Engine
 * Add or toggle outlets freely without modifying index.html
 */

window.TRUSTED_SOURCES = [
  // --- TIER-1 NATIONAL PRESS ---
  { name: "The Times of India", domain: "timesofindia.indiatimes.com", tier: "National Press", active: true },
  { name: "Hindustan Times", domain: "hindustantimes.com", tier: "National Press", active: true },
  { name: "The Indian Express", domain: "indianexpress.com", tier: "National Press", active: true },
  { name: "The Economic Times", domain: "economictimes.indiatimes.com", tier: "National Press", active: true },
  { name: "The Hindu", domain: "thehindu.com", tier: "National Press", active: true },
  { name: "LiveMint", domain: "livemint.com", tier: "National Press", active: true },
  { name: "ThePrint", domain: "theprint.in", tier: "National Press", active: true },
  { name: "The Tribune", domain: "tribuneindia.com", tier: "National Press", active: true },
  { name: "Business Standard", domain: "business-standard.com", tier: "National Press", active: true },
  { name: "Deccan Herald", domain: "deccanherald.com", tier: "National Press", active: true },
  { name: "NDTV", domain: "ndtv.com", tier: "National Press", active: true },
  { name: "ANI News", domain: "aninews.in", tier: "National Press", active: true },

  // --- ADDITIONAL NATIONAL / INVESTIGATIVE COVERAGE ---
  { name: "India Today", domain: "indiatoday.in", tier: "National Press", active: true },
  { name: "News18", domain: "news18.com", tier: "National Press", active: true },
  { name: "The New Indian Express", domain: "newindianexpress.com", tier: "National Press", active: true },
  { name: "The Wire", domain: "thewire.in", tier: "National Press", active: true },
  { name: "Scroll.in", domain: "scroll.in", tier: "National Press", active: true },
  { name: "The Week", domain: "theweek.in", tier: "National Press", active: true },

  // --- ADDITIONAL STRATEGIC RESEARCH ---
  { name: "United Service Institution of India", domain: "usiofindia.org", tier: "Think Tank", active: true },
  { name: "Institute of Peace and Conflict Studies", domain: "ipcs.org", tier: "Think Tank", active: true },
  { name: "Vivekananda International Foundation", domain: "vifindia.org", tier: "Think Tank", active: true },

  // --- REGIONAL & HIMALAYAN SPECIALIST OUTLETS ---
  { name: "Sikkim Express", domain: "sikkimexpress.com", tier: "Regional / Himalayan", active: true },
  { name: "Sikkim Chronicle", domain: "thesikkimchronicle.com", tier: "Regional / Himalayan", active: true },
  { name: "Northeast Today", domain: "northeasttoday.in", tier: "Regional / Himalayan", active: true },
  { name: "The Arunachal Times", domain: "arunachaltimes.in", tier: "Regional / Himalayan", active: true },
  { name: "Daily Excelsior", domain: "dailyexcelsior.com", tier: "Regional / Himalayan", active: true },
  { name: "Greater Kashmir", domain: "greaterkashmir.com", tier: "Regional / Himalayan", active: true },
  { name: "Phayul", domain: "phayul.com", tier: "Tibet Specialist", active: true },
  { name: "Central Tibetan Administration", domain: "tibet.net", tier: "Tibet Specialist", active: true },

  // --- STRATEGIC THINK TANKS ---
  { name: "Observer Research Foundation (ORF)", domain: "orfonline.org", tier: "Think Tank", active: true },
  { name: "Manohar Parrikar IDSA", domain: "idsa.in", tier: "Think Tank", active: true },
  { name: "The Diplomat", domain: "thediplomat.com", tier: "Think Tank", active: true },
  { name: "Carnegie India", domain: "carnegieendowment.org", tier: "Think Tank", active: true },
  { name: "CLAWS", domain: "claws.in", tier: "Think Tank", active: true },
  { name: "CAPS India", domain: "capsindia.org", tier: "Think Tank", active: true },

  // --- OFFICIAL GOVERNMENT RELEASES ---
  { name: "Press Information Bureau (PIB)", domain: "pib.gov.in", tier: "Official Govt", active: true },
  { name: "Ministry of External Affairs", domain: "mea.gov.in", tier: "Official Govt", active: true },
  { name: "Ministry of Defence", domain: "mod.gov.in", tier: "Official Govt", active: true }
];

window.SECTOR_CONFIG = {
  ALL: {
    label: "All Sectors",
    keywords: '(Ladakh OR "Arunachal Pradesh" OR Sikkim OR Tibet OR LAC OR "border security" OR "defence ministry")'
  },
  STRATEGIC: {
    label: "Security & Strategic Affairs",
    keywords: '("national security" OR "strategic affairs" OR LAC OR "Indian Army" OR "defence" OR "maritime security" OR "foreign policy")'
  },
  LADAKH: {
    label: "Ladakh",
    keywords: '(Ladakh OR Leh OR Galwan OR Demchok OR Depsang OR Pangong OR Siachen OR Chushul)'
  },
  ARUNACHAL: {
    label: "Arunachal Pradesh",
    keywords: '("Arunachal Pradesh" OR Tawang OR Itanagar OR Dibang OR Kibithu OR McMahon OR "frontier highway")'
  },
  SIKKIM: {
    label: "Sikkim",
    keywords: '(Sikkim OR Gangtok OR Nathula OR Doklam OR "Chumbi Valley" OR "Siliguri Corridor")'
  },
  TIBET: {
    label: "Tibet",
    keywords: '(Tibet OR Tibetan OR "Dalai Lama" OR Lhasa OR Dharamshala OR "Yarlung Tsangpo")'
  }
};