"""Bouwt index.html (Nederlands) en index-en.html (Engels) uit de teksten hieronder.

Gebruik:  python bouw/bouw.py   (vanuit de map websitecv)
Teksten aanpassen gebeurt enkel in dit bestand; de html wordt telkens opnieuw gemaakt.
"""
import io
import os
from html import escape as e

HIER = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HIER)

LINKEDIN = "https://www.linkedin.com/in/jochen-thoelen-b83106189"
MAIL = "jochen_thoelen@telenet.be"
PDF = "cv/curriculum_vitae_Jochen_Thoelen.pdf"
FORMSPREE = "https://formspree.io/f/mwvnkgon"
URL = "https://www.cv-jochen-thoelen.be/"

# ---------- lijnpictogrammen ----------
ICO = {
    "server": '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01M12 7h4M12 17h4"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "bolt": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
    "cloud": '<path d="M7 18h10a4 4 0 0 0 .5-8 6 6 0 0 0-11.5 1.5A3.3 3.3 0 0 0 7 18z"/>',
    "laptop": '<rect x="5" y="5" width="14" height="10" rx="1.5"/><path d="M3 19h18"/>',
    "db": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>',
    "ticket": '<path d="M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4z"/><path d="M10 7v10" stroke-dasharray="2 2"/>',
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "code": '<path d="M9 8l-4 4 4 4M15 8l4 4-4 4"/>',
    "pin": '<path d="M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "flag": '<path d="M6 21V4M6 4h11l-2 4 2 4H6"/>',
    "car": '<path d="M5 16h14v-4l-2-5H7l-2 5z"/><circle cx="8" cy="16.5" r="1.5"/><circle cx="16" cy="16.5" r="1.5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 7l8 6 8-6"/>',
    "in": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    "down": '<path d="M12 4v12M6 11l6 6 6-6M5 20h14"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 4a3 3 0 0 1 0 6M21 20c0-2.6-1.6-4.8-4-5.6"/>',
    "grow": '<path d="M4 18l6-6 4 4 6-8"/><path d="M15 8h5v5"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
}


def ico(name, cls="svg-ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICO[name]}</svg>'


# ---------- loopbaan (gedeeld, met vertaling per taal) ----------
JOBS = [
    dict(
        when={"nl": "Sep 2026 - heden", "en": "Sep 2026 - present"}, now=True, edu=False,
        title={"nl": "Technical Application Manager", "en": "Technical Application Manager"},
        org={"nl": "Vion, team GIS CCoE (gedetacheerd via Kembit)", "en": "Vion, GIS CCoE team (seconded via Kembit)"},
        show=5,
        items={"nl": [
            "2de lijn voor TOPdesk-incidenten en changes op Windows-servers in een internationale omgeving (Nederland en Duitsland), met T-Systems als servicedesk",
            "Beheer van servers in twee Active Directory-omgevingen: domain controllers, DHCP, PKI/certificaten, RDS/RemoteApp en printservers",
            "Analyse van servercrashes via crash dumps en eventlogs, opgelost met gerichte patching",
            "SQL Server-troubleshooting: transaction logs, onderhoudsjobs, geheugengebruik en opvolging van back-ups",
            "Opvolging van back-ups in NetBackup (Cohesity) en MABS/DPM",
            "Opvolging van patching via Azure Update Management (maintenance configurations voor Azure en Azure Local)",
            "Herstel van Windows-componenten met DISM/CBS en opvolging van diskcapaciteit met changes voor uitbreidingen",
            "Exchange hybride (on-prem en Exchange Online): shared mailboxen, mailflow en throttling",
            "Beheer van Azure Virtual Desktop met App attach (MSIX) RemoteApps, inclusief runtime-problemen op session hosts",
            "SCCM-distributiepuntbeheer",
            "Opvolging van monitoring-alerts via Azure Arc en Azure Monitor",
            "Samenwerking met T-Systems (servicedesk en DBA), applicatie-eigenaars (TAM/FAM), projectmanagement en lokale IT in Nederland en Duitsland",
        ], "en": [
            "2nd-line handling of TOPdesk incidents and changes for Windows servers in an international environment (Netherlands and Germany), with T-Systems as service desk",
            "Managing servers in two Active Directory environments: domain controllers, DHCP, PKI/certificates, RDS/RemoteApp and print servers",
            "Analysing server crashes using crash dumps and event logs, resolved with targeted patching",
            "SQL Server troubleshooting: transaction logs, maintenance jobs, memory usage and backup follow-up",
            "Backup follow-up in NetBackup (Cohesity) and MABS/DPM",
            "Patch follow-up via Azure Update Management (maintenance configurations for Azure and Azure Local)",
            "Repairing Windows components with DISM/CBS and monitoring disk capacity, with changes for expansions",
            "Exchange hybrid (on-prem and Exchange Online): shared mailboxes, mail flow and throttling",
            "Managing Azure Virtual Desktop with App attach (MSIX) RemoteApps, including runtime issues on session hosts",
            "SCCM distribution point management",
            "Following up monitoring alerts via Azure Arc and Azure Monitor",
            "Working with T-Systems (service desk and DBA), application owners (TAM/FAM), project management and local IT in the Netherlands and Germany",
        ]},
        chips=["Windows Server", "Active Directory", "SQL Server", "NetBackup", "Azure Arc", "Azure Virtual Desktop", "Exchange", "SCCM", "PowerShell", "TOPdesk"],
    ),
    dict(
        when={"nl": "Apr 2026 - heden", "en": "Apr 2026 - present"}, now=True, edu=False,
        title={"nl": "Medior Beheerder", "en": "Medior Administrator"},
        org={"nl": "Kembit", "en": "Kembit"}, show=4,
        items={"nl": [
            "Modern werkplekbeheer als kerntaak in een hybride Microsoft-omgeving",
            "Beheer van Azure, Microsoft 365, Exchange Online en SharePoint",
            "Endpoint management met Microsoft Intune en Windows Autopilot",
            "Endpoint security met SentinelOne",
            "Monitoring en RMM via N-able / N-central en ConnectWise",
            "Service management en ticketing via TOPdesk",
            "Back-upoplossingen met Azure Backup en Uniserver",
        ], "en": [
            "Modern workplace management as core task in a hybrid Microsoft environment",
            "Managing Azure, Microsoft 365, Exchange Online and SharePoint",
            "Endpoint management with Microsoft Intune and Windows Autopilot",
            "Endpoint security with SentinelOne",
            "Monitoring and RMM via N-able / N-central and ConnectWise",
            "Service management and ticketing via TOPdesk",
            "Backup solutions with Azure Backup and Uniserver",
        ]},
        chips=["Azure", "Microsoft 365", "Intune", "Autopilot", "SentinelOne", "N-able", "ConnectWise", "TOPdesk"],
    ),
    dict(
        when={"nl": "2025 - 2026", "en": "2025 - 2026"}, now=False, edu=True,
        title={"nl": "Systeem- en Netwerkbeheer", "en": "System and Network Administration"},
        org={"nl": "VDAB, Genk (afgerond)", "en": "VDAB, Genk (completed)"}, show=6,
        items={"nl": [
            "Windows Server configuratie en beheer",
            "Azure cloud fundamentals en implementatie",
            "CCNA networking principes en praktijk",
            "Microsoft 365 beheer en PowerShell scripting",
            "VMware virtualisatie en ITIL processen",
            "Linux basisbeheer",
        ], "en": [
            "Windows Server configuration and management",
            "Azure cloud fundamentals and implementation",
            "CCNA networking principles and practice",
            "Microsoft 365 administration and PowerShell scripting",
            "VMware virtualisation and ITIL processes",
            "Linux basic administration",
        ]},
        chips=["Windows Server", "Azure", "CCNA", "PowerShell", "VMware", "ITIL"],
    ),
    dict(
        when={"nl": "2019 - 2024", "en": "2019 - 2024"}, now=False, edu=False,
        title={"nl": "ICT Field Engineer", "en": "ICT Field Engineer"},
        org={"nl": "Unit-t, Mechelen", "en": "Unit-t, Mechelen"}, show=3,
        items={"nl": [
            "Gecertificeerd Field Service Engineer ICT voor Dell en HP",
            "Herstellingen, upgrades en modificaties van desktops, laptops en servers in B2B-omgeving",
            "Installatie en configuratie van informatica-uitrusting",
            "Hardware troubleshooting en onderhoud op locatie bij klanten",
            "Technische ondersteuning en klantgerichte service",
        ], "en": [
            "Certified Field Service Engineer ICT for Dell and HP",
            "Repairs, upgrades and modifications of desktops, laptops and servers in a B2B environment",
            "Installation and configuration of IT equipment",
            "Hardware troubleshooting and on-site maintenance at customers",
            "Technical support and customer-oriented service",
        ]},
        chips=["Hardware", "Dell", "HP", "B2B Support", "Field Service"],
    ),
    dict(
        when={"nl": "2020 - 2023", "en": "2020 - 2023"}, now=False, edu=False,
        title={"nl": "Zelfstandige in bijberoep", "en": "Self-employed (side business)"},
        org={"nl": "JT-computers, Linkhout", "en": "JT-computers, Linkhout"}, show=4,
        items={"nl": [
            "Verkoop en herstellingen van laptops, pc's en accessoires",
            "Webdesign en kleine webprojecten voor lokale klanten",
            "IT-consultancy en technisch advies voor particulieren en kmo's",
            "Opbouwen van klantenrelaties en ondernemersvaardigheden",
        ], "en": [
            "Sales and repairs of laptops, PCs and accessories",
            "Web design and small web projects for local customers",
            "IT consultancy and technical advice for individuals and SMEs",
            "Building customer relationships and entrepreneurial skills",
        ]},
        chips=["Ondernemerschap|Entrepreneurship", "Webdesign|Web design", "IT Support", "Klantenservice|Customer service"],
    ),
    dict(
        when={"nl": "2011 - 2019", "en": "2011 - 2019"}, now=False, edu=False,
        title={"nl": "Telecom Engineer", "en": "Telecom Engineer"},
        org={"nl": "Janssens Field Services, Antwerpen", "en": "Janssens Field Services, Antwerp"}, show=3,
        items={"nl": [
            "Telecom engineer Proximus bij particulieren",
            "Telecom engineer Proximus ProfMarket: professionele installaties",
            "VoIP-installaties en configuratie",
            "Installatie van Cisco-routers en One Access-routers",
            "Netwerkconfiguratie en troubleshooting",
            "Breedband internet en telefonieoplossingen",
        ], "en": [
            "Telecom engineer Proximus for residential customers",
            "Telecom engineer Proximus ProfMarket: professional installations",
            "VoIP installations and configuration",
            "Installation of Cisco routers and One Access routers",
            "Network configuration and troubleshooting",
            "Broadband internet and telephony solutions",
        ]},
        chips=["Telecom", "VoIP", "Cisco", "Netwerken|Networking", "Proximus"],
    ),
    dict(
        when={"nl": "2011", "en": "2011"}, now=False, edu=True,
        title={"nl": "SharePoint Administrator", "en": "SharePoint Administrator"},
        org={"nl": "Multimedi, Lummen", "en": "Multimedi, Lummen"}, show=5,
        items={"nl": [
            "Opleiding tot SharePoint Administrator",
            "SharePoint configuratie en beheer",
            "Windows OS diepgaande kennis",
            "SQL Server beheer en databaseconcepten",
            "Systeemtools en beheertools",
        ], "en": [
            "Training to become SharePoint Administrator",
            "SharePoint configuration and management",
            "In-depth Windows OS knowledge",
            "SQL Server management and database concepts",
            "System tools and management tools",
        ]},
        chips=["SharePoint", "Windows OS", "SQL Server"],
    ),
    dict(
        when={"nl": "2008 - 2011", "en": "2008 - 2011"}, now=False, edu=False,
        title={"nl": "PABX / Healthcare IT & Telecom", "en": "PABX / Healthcare IT & Telecom"},
        org={"nl": "Essec-BNS, Paal-Beringen", "en": "Essec-BNS, Paal-Beringen"}, show=4,
        items={"nl": [
            "Installatie van telefooncentrales: Alcatel OXO/OXE en Forum-centrales Proximus",
            "Installatie van verpleegoproepsystemen in zorginstellingen",
            "Healthcare IT-infrastructuur en ondersteuning",
            "Technische implementatie en klantenopleiding",
        ], "en": [
            "Installation of telephone exchanges: Alcatel OXO/OXE and Forum exchanges Proximus",
            "Installation of nurse call systems in healthcare facilities",
            "Healthcare IT infrastructure and support",
            "Technical implementation and customer training",
        ]},
        chips=["PABX", "Alcatel", "Healthcare IT", "Telefonie|Telephony"],
    ),
]

# ---------- vaardigheden ----------
SKILLS = [
    ("server", {"nl": "Servers en infrastructuur", "en": "Servers and infrastructure"},
     ["Windows Server 2019/2022", "Active Directory", "DNS / DHCP", "PKI / certificaten|PKI / certificates", "RDS / RemoteApp", "Group Policy"]),
    ("db", {"nl": "Data en back-up", "en": "Data and backup"},
     ["SQL Server", "NetBackup (Cohesity)", "MABS / DPM", "Azure Backup", "Uniserver"]),
    ("cloud", {"nl": "Azure en cloud", "en": "Azure and cloud"},
     ["Azure Arc", "Azure Update Management", "Azure Monitor", "Azure Virtual Desktop", "Entra Connect"]),
    ("laptop", {"nl": "Modern werkplek", "en": "Modern workplace"},
     ["Microsoft 365", "Exchange Online en hybride|Exchange Online and hybrid", "SharePoint", "Intune en Autopilot|Intune and Autopilot", "SCCM"]),
    ("ticket", {"nl": "Service en monitoring", "en": "Service and monitoring"},
     ["TOPdesk", "Incident- en changebeheer|Incident and change management", "N-able / N-central", "ConnectWise", "SentinelOne"]),
    ("code", {"nl": "Automatisatie en AI", "en": "Automation and AI"},
     ["PowerShell", "DISM / CBS", "Werken met AI-tools (Claude, ChatGPT)|Working with AI tools (Claude, ChatGPT)", "Websites bouwen met AI-hulp|Building websites with AI assistance", "HTML / CSS basis|HTML / CSS basics"]),
]

TICKER = ["Windows Server", "Active Directory", "SQL Server", "Azure Arc", "NetBackup", "Azure Virtual Desktop",
          "Exchange", "Intune", "PowerShell", "SCCM", "TOPdesk", "Microsoft 365", "PKI", "SentinelOne"]

T = {
    "nl": dict(
        file="index.html", other="index-en.html", locale="nl_BE",
        title="Jochen Thoelen | Technical Application Manager en Medior Beheerder",
        desc="Cv en portfolio van Jochen Thoelen: Technical Application Manager bij Vion (via Kembit) en Medior Beheerder bij Kembit. Windows Server, SQL Server, Azure en modern werkplekbeheer.",
        intro_sub="Technical Application Manager",
        nav=[("#over", "Over mij"), ("#loopbaan", "Loopbaan"), ("#expertise", "Expertise"), ("#projecten", "Projecten"), ("#contact", "Contact")],
        cv_btn="Download cv",
        eyebrow="Technical Application Manager bij Vion &middot; Medior Beheerder bij Kembit",
        h1=("Jochen", "Thoelen"),
        lead="Ruim 15 jaar in hardware, telecom en netwerken, vandaag in serverbeheer. Ik hou <strong>Windows-servers, SQL Server, back-ups en Azure</strong> gezond in een internationale omgeving, en ondersteun klanten van Kembit in Microsoft 365 en Azure.",
        cta2="Bekijk mijn loopbaan",
        statement='Van telefooncentrales en routers <span class="dim">tot domain controllers, SQL Server en Azure.</span> Elke stap bouwde verder op de vorige. <span class="dim">Vandaag los ik op wat anderen laat stilvallen.</span>',
        stats=[(15, "+", "jaar ervaring in IT en telecom"), (2, "", "landen in beheer: Nederland en Duitsland"), (10, "+", "projecten voltooid")],
        about_label="Over mij", about_h="Gedreven door <span class=\"accent\">passie</span>",
        about_p=[
            "Mijn IT-carri&egrave;re is ontstaan uit pure passie en doorzettingsvermogen. Als hobbyist dompelde ik mezelf onder in IT, terwijl ik jarenlang als technieker werkte in hardware, telecom en netwerken.",
            "In 2026 rondde ik de opleiding Systeem- en Netwerkbeheer bij VDAB af. Sinds april 2026 werk ik als <strong>Medior Beheerder bij Kembit</strong>, en sinds september 2026 ben ik 3 dagen per week via Kembit gedetacheerd bij <strong>Vion als Technical Application Manager</strong> in het team GIS CCoE. De andere 2 dagen werk ik voor klanten van Kembit.",
        ],
        facts=[("pin", "Linkhout-Lummen, Belgi&euml;"), ("cal", "Geboren op 10 april 1986"), ("flag", "Nationaliteit: Belg"), ("car", "Rijbewijs B")],
        portrait_cap=("Jochen Thoelen", "Linkhout-Lummen"),
        focus=[
            ("server", "Infrastructuur", "Ruime ervaring met Windows Server, Active Directory en netwerkoplossingen, van domain controllers en PKI tot RDS en printservers."),
            ("shield", "Security", "Security-first mindset met praktische ervaring in AGDLP-principes, toegangscontroles, auditing en compliance best practices."),
            ("bolt", "Automatisatie", "Processen stroomlijnen met PowerShell, Group Policy en cloudintegratie, voor meer effici&euml;ntie en betrouwbaarheid."),
            ("spark", "AI-assistentie", "Dankzij AI-tools bouw ik moderne websites en applicaties zonder diepgaande programmeerkennis."),
        ],
        career_label="Loopbaan", career_h="Werkervaring en <span class=\"accent\">opleiding</span>",
        career_sub="Van technieker op de baan tot serverbeheer in een internationale omgeving.",
        kind_now="Nu", kind_job="Werk", kind_edu="Opleiding",
        more="Toon alle taken", less="Toon minder",
        pdf_h="Liever op papier?", pdf_p="Het volledige cv op &eacute;&eacute;n A4, klaar om te printen of door te sturen.", pdf_btn="Download cv (pdf)",
        skills_label="Expertise", skills_h="Waar ik dagelijks <span class=\"accent\">mee werk</span>",
        skills_sub="De technologie die ik vandaag beheer, aangevuld met wat ik meebracht uit vorige jobs en opleidingen.",
        proj_label="Projecten", proj_h="Uitgelichte <span class=\"accent\">projecten</span>",
        proj_sub="Eigen software voor de Microsoft-wereld, en een selectie uit mijn opleiding en wat ik met AI-hulp bouw.",
        projects=[
            dict(tags="Eigen software &middot; Microsoft 365 &middot; SharePoint", title="NibeO Migration Tool", shot="mig", wide=True,
                 text="Eigen Windows-app om de bestanden van een server of NAS over te zetten naar SharePoint. Ontstaan toen de standaardtool van Microsoft bij een kmo bleef vastlopen, en daarna uitgebouwd tot een volwaardig product.",
                 feat=["Hervat na elke onderbreking, ook bij bestanden van honderden gigabytes", "Blijft vanzelf binnen de limieten van Microsoft 365", "Controleert vooraf namen en paden, en achteraf elk bestand", "Wijzigt nooit de bron en verwijdert niets in SharePoint", "Volledig rapport als bewijs dat alles is overgekomen"],
                 stat="159.000", stat_sub="bestanden en ruim 170 GB overgezet en nagekeken, niets ontbrak", url=None),
            dict(tags="Eigen software &middot; Microsoft Intune &middot; In ontwikkeling", title="NibeO Intune Packager", shot="intune", wide=True,
                 text="Windows-app die van een msi, exe, msix, script of winget-pakket bijna automatisch een Intune-app maakt, en die met alle instellingen meteen naar Intune oplaadt.",
                 feat=["Installatiebestand slepen of software zoeken via winget", "Analyseert het pakket en vult de Intune-instellingen zelf in", "Maakt het .intunewin-pakket en laadt het op naar Intune", "Profielen per klant", "Zoekt updates via winget en behoudt eigen aanpassingen"],
                 note="Werkt in een testomgeving; de eerste proef in een echte tenant volgt.", url=None),
            dict(tags="Infrastructuur &middot; Windows Server &middot; Security", title="Active Directory &amp; Windows Server: Electro", shot="ad",
                 text="Een realistische Active Directory-omgeving voor een fictieve kmo, met focus op structuur, security, schaalbaarheid en beheerbaarheid. Onderdeel van mijn VDAB-opleiding.",
                 feat=["Logische OU-structuur per afdeling", "AGDLP-model voor toegangsbeheer", "Access-Based Enumeration voor file shares", "Uitgebreide Group Policy-configuratie", "File system auditing en logging"],
                 url="https://xantar-86.github.io/jochen-thoelen.github.io/ad-electro/"),
            dict(tags="AI-assistentie &middot; Next.js &middot; Webapplicatie", title="Botje / Family Hub", shot="app",
                 text="Een uitgebreide webapplicatie voor gezinsplanning en automatisatie, volledig gebouwd met AI-tools.",
                 feat=["Next.js-applicatie met modulaire architectuur", "Supabase-backend met authenticatie", "Google Calendar API-integratie", "OneDrive-bestandsbeheer", "Boodschappenlijsten met QR-codes"],
                 url="https://xantar-86.github.io/jochen-thoelen.github.io/botje-familyhub/"),
        ],
        proj_btn="Bekijk project",
        other_work=[("code", "Procesautomatisatie", "PowerShell-scripts voor geautomatiseerde beheertaken, user provisioning en rapportage."),
                    ("laptop", "Responsive webdesign", "Mobile-first webinterfaces met focus op gebruiksgemak voor niet-technische gebruikers."),
                    ("cloud", "Cloudintegratie", "Projecten die on-premises infrastructuur verbinden met clouddiensten en API's.")],
        amb_label="Toekomstvisie", amb_h="Waar ik <span class=\"accent\">naartoe werk</span>",
        amb_sub="Blijven groeien in IT, met infrastructuurkennis als basis en een praktische, security-first aanpak.",
        amb=[("grow", "Professionele groei", "Mijn expertise verder uitbreiden in enterprise IT-omgevingen, met steeds complexere uitdagingen.",
              ["Enterprise-scale infrastructuur", "Cloudarchitectuur en migratie", "Automatisatie met PowerShell en AI"]),
             ("users", "Samenwerking", "Werken in teams waar kennisdeling en samen problemen oplossen tot goede oplossingen leiden.",
              ["Cross-functionele samenwerking", "Duidelijke communicatie", "Kennisdeling"]),
             ("spark", "Innovatie", "Bij blijven met nieuwe technologie, met een praktische, security-first mindset.",
              ["Moderne infrastructuurautomatisatie", "AI-tools voor automatisatie", "Security best practices"]),
             ("heart", "Balans", "Ik woon in Linkhout-Lummen en hecht belang aan flexibiliteit en tijd om bij te leren.",
              ["Hybride werken", "Tijd voor ontwikkeling", "Zinvolle projecten"])],
        interest_label="Interessegebieden",
        interest=["Systeembeheer", "Infrastructure engineering", "Cloudoplossingen", "IT-security", "Serverbeheer", "Webdesign met AI"],
        contact_label="Contact", contact_h="Laten we <span class=\"accent\">kennismaken</span>",
        contact_sub="Een vraag, een project of gewoon een gesprek over technologie? Stuur gerust een bericht.",
        ways=[("in", "LinkedIn", "Jochen Thoelen", LINKEDIN), ("mail", "E-mail", MAIL, "mailto:" + MAIL), ("pin", "Locatie", "Linkhout-Lummen, Belgi&euml;", None)],
        form_h="Stuur een bericht", f_name="Naam", f_mail="E-mail", f_subj="Onderwerp", f_msg="Bericht", f_send="Verstuur bericht",
        f_wait="Bericht wordt verstuurd...", f_ok="Bedankt, uw bericht is verstuurd. Ik antwoord zo snel mogelijk.",
        f_err="Versturen lukte niet. Probeer het later opnieuw of mail rechtstreeks naar " + MAIL + ".",
        footer="Gebouwd met AI-hulp.",
    ),
    "en": dict(
        file="index-en.html", other="index.html", locale="en_GB",
        title="Jochen Thoelen | Technical Application Manager and Medior Administrator",
        desc="CV and portfolio of Jochen Thoelen: Technical Application Manager at Vion (via Kembit) and Medior Administrator at Kembit. Windows Server, SQL Server, Azure and modern workplace.",
        intro_sub="Technical Application Manager",
        nav=[("#over", "About"), ("#loopbaan", "Career"), ("#expertise", "Expertise"), ("#projecten", "Projects"), ("#contact", "Contact")],
        cv_btn="Download CV",
        eyebrow="Technical Application Manager at Vion &middot; Medior Administrator at Kembit",
        h1=("Jochen", "Thoelen"),
        lead="Over 15 years in hardware, telecom and networking, today in server management. I keep <strong>Windows servers, SQL Server, backups and Azure</strong> healthy in an international environment, and support Kembit clients in Microsoft 365 and Azure.",
        cta2="View my career",
        statement='From telephone exchanges and routers <span class="dim">to domain controllers, SQL Server and Azure.</span> Every step built on the one before. <span class="dim">Today I solve what brings others to a halt.</span>',
        stats=[(15, "+", "years of experience in IT and telecom"), (2, "", "countries managed: the Netherlands and Germany"), (10, "+", "projects completed")],
        about_label="About me", about_h="Driven by <span class=\"accent\">passion</span>",
        about_p=[
            "My IT career grew out of pure passion and perseverance. As a hobbyist I immersed myself in IT, while working for years as a technician in hardware, telecom and networking.",
            "In 2026 I completed the System and Network Administration training at VDAB. Since April 2026 I have been working as <strong>Medior Administrator at Kembit</strong>, and since September 2026 I am seconded by Kembit to <strong>Vion as Technical Application Manager</strong> in the GIS CCoE team, 3 days a week. The other 2 days I work for Kembit clients.",
        ],
        facts=[("pin", "Linkhout-Lummen, Belgium"), ("cal", "Born 10 April 1986"), ("flag", "Nationality: Belgian"), ("car", "Driving licence B")],
        portrait_cap=("Jochen Thoelen", "Linkhout-Lummen"),
        focus=[
            ("server", "Infrastructure", "Extensive experience with Windows Server, Active Directory and network solutions, from domain controllers and PKI to RDS and print servers."),
            ("shield", "Security", "Security-first mindset with practical experience in AGDLP principles, access controls, auditing and compliance best practices."),
            ("bolt", "Automation", "Streamlining processes with PowerShell, Group Policy and cloud integration, for more efficiency and reliability."),
            ("spark", "AI assistance", "Thanks to AI tools I build modern websites and applications without in-depth programming knowledge."),
        ],
        career_label="Career", career_h="Experience and <span class=\"accent\">education</span>",
        career_sub="From field technician to server management in an international environment.",
        kind_now="Now", kind_job="Work", kind_edu="Education",
        more="Show all tasks", less="Show less",
        pdf_h="Prefer paper?", pdf_p="The full CV on a single A4 page, ready to print or forward.", pdf_btn="Download CV (pdf)",
        skills_label="Expertise", skills_h="What I <span class=\"accent\">work with</span> daily",
        skills_sub="The technology I manage today, plus what I brought from previous jobs and training.",
        proj_label="Projects", proj_h="Featured <span class=\"accent\">projects</span>",
        proj_sub="My own software for the Microsoft world, plus a selection from my training and what I build with AI assistance.",
        projects=[
            dict(tags="Own software &middot; Microsoft 365 &middot; SharePoint", title="NibeO Migration Tool", shot="mig", wide=True,
                 text="My own Windows app to move files from a server or NAS to SharePoint. It started when Microsoft's standard tool kept stalling at an SME, and grew into a complete product.",
                 feat=["Resumes after every interruption, even with files of hundreds of gigabytes", "Automatically stays within Microsoft 365 limits", "Checks names and paths beforehand, and every file afterwards", "Never changes the source and never deletes anything in SharePoint", "Full report as proof that everything arrived"],
                 stat="159,000", stat_sub="files and over 170 GB migrated and verified, nothing missing", url=None),
            dict(tags="Own software &middot; Microsoft Intune &middot; In development", title="NibeO Intune Packager", shot="intune", wide=True,
                 text="Windows app that turns an msi, exe, msix, script or winget package into an Intune app almost automatically, and uploads it to Intune with all settings.",
                 feat=["Drag in an installer or search software via winget", "Analyses the package and fills in the Intune settings", "Builds the .intunewin package and uploads it to Intune", "Profiles per client", "Finds updates via winget and keeps your own changes"],
                 note="Works in a test environment; the first trial in a real tenant is next.", url=None),
            dict(tags="Infrastructure &middot; Windows Server &middot; Security", title="Active Directory &amp; Windows Server: Electro", shot="ad",
                 text="A realistic Active Directory environment for a fictional SME, focused on structure, security, scalability and manageability. Part of my VDAB training.",
                 feat=["Logical OU structure per department", "AGDLP model for access management", "Access-Based Enumeration for file shares", "Comprehensive Group Policy configuration", "File system auditing and logging"],
                 url="https://xantar-86.github.io/jochen-thoelen.github.io/ad-electro/"),
            dict(tags="AI assistance &middot; Next.js &middot; Web application", title="Botje / Family Hub", shot="app",
                 text="A comprehensive web application for family planning and automation, fully built with AI tools.",
                 feat=["Next.js application with modular architecture", "Supabase backend with authentication", "Google Calendar API integration", "OneDrive file management", "Shopping lists with QR codes"],
                 url="https://xantar-86.github.io/jochen-thoelen.github.io/botje-familyhub/"),
        ],
        proj_btn="View project",
        other_work=[("code", "Process automation", "PowerShell scripts for automated administration tasks, user provisioning and reporting."),
                    ("laptop", "Responsive web design", "Mobile-first web interfaces focused on usability for non-technical users."),
                    ("cloud", "Cloud integration", "Projects connecting on-premises infrastructure with cloud services and APIs.")],
        amb_label="Future vision", amb_h="Where I'm <span class=\"accent\">headed</span>",
        amb_sub="Continuing to grow in IT, with infrastructure knowledge as a foundation and a practical, security-first approach.",
        amb=[("grow", "Professional growth", "Further expanding my expertise in enterprise IT environments, with increasingly complex challenges.",
              ["Enterprise-scale infrastructure", "Cloud architecture and migration", "Automation with PowerShell and AI"]),
             ("users", "Collaboration", "Working in teams where knowledge sharing and solving problems together lead to good solutions.",
              ["Cross-functional collaboration", "Clear communication", "Knowledge sharing"]),
             ("spark", "Innovation", "Keeping up with new technology, with a practical, security-first mindset.",
              ["Modern infrastructure automation", "AI tools for automation", "Security best practices"]),
             ("heart", "Balance", "I live in Linkhout-Lummen and value flexibility and time to keep learning.",
              ["Hybrid working", "Time for development", "Meaningful projects"])],
        interest_label="Areas of interest",
        interest=["System administration", "Infrastructure engineering", "Cloud solutions", "IT security", "Server management", "Web design with AI"],
        contact_label="Contact", contact_h="Let's <span class=\"accent\">connect</span>",
        contact_sub="A question, a project or just a conversation about technology? Feel free to send a message.",
        ways=[("in", "LinkedIn", "Jochen Thoelen", LINKEDIN), ("mail", "E-mail", MAIL, "mailto:" + MAIL), ("pin", "Location", "Linkhout-Lummen, Belgium", None)],
        form_h="Send a message", f_name="Name", f_mail="E-mail", f_subj="Subject", f_msg="Message", f_send="Send message",
        f_wait="Sending your message...", f_ok="Thank you, your message has been sent. I will reply as soon as possible.",
        f_err="Sending failed. Please try again later or e-mail " + MAIL + " directly.",
        footer="Built with AI assistance.",
    ),
}


def pick(text, lang):
    """'nl|en' in een lijst met gedeelde labels."""
    if "|" in text:
        nl, en = text.split("|", 1)
        return nl if lang == "nl" else en
    return text


def career(lang, t):
    out = []
    for j in JOBS:
        items = j["items"][lang]
        lis = "".join(
            f'<li{" class=\"extra\"" if i >= j["show"] else ""}>{e(x)}</li>' for i, x in enumerate(items))
        more = ""
        if len(items) > j["show"]:
            more = (f'<button class="more" type="button" aria-expanded="false" data-more="{t["more"]}" data-less="{t["less"]}">'
                    f'<span>{t["more"]}</span>{ico("chev")}</button>')
        chips = "".join(f"<span>{e(pick(c, lang))}</span>" for c in j["chips"])
        kind = (f'<span class="kind now">{t["kind_now"]}</span>' if j["now"]
                else f'<span class="kind">{t["kind_edu"] if j["edu"] else t["kind_job"]}</span>')
        out.append(f'''
        <li class="job{" edu" if j["edu"] else ""} reveal">
          <div class="job-when"><time>{j["when"][lang]}</time>{kind}</div>
          <div class="job-body">
            <h3>{e(j["title"][lang])}</h3>
            <p class="org">{e(j["org"][lang])}</p>
            <ul>{lis}</ul>{more}
            <div class="chips">{chips}</div>
          </div>
        </li>''')
    return "".join(out)


def shot(p):
    kind = p["shot"]
    if kind == "mig":
        return (f'<div class="shot shot-app"><img class="app-icon" src="img/migration-tool.png" alt="" width="320" height="320">'
                '<div class="app-rows"><i><b style="--w:100%"></b></i><i><b style="--w:100%"></b></i><i><b style="--w:86%"></b></i><i><b style="--w:62%"></b></i></div>'
                f'<div class="app-stat"><strong>{p["stat"]}</strong><span>{p["stat_sub"]}</span></div></div>')
    if kind == "intune":
        return ('<div class="shot shot-app shot-intune"><img class="app-icon" src="img/intune-packager.png" alt="" width="320" height="320">'
                '<div class="pipe"><span>.msi</span><span>.exe</span><span>.msix</span><span>winget</span></div>'
                '<div class="pipe-arrow"></div><div class="pipe-out">.intunewin<em>Intune</em></div></div>')
    if kind == "ad":
        return ('<div class="shot"><div class="ou">'
                '<div class="ou-row"><i></i><b></b></div>'
                '<div class="ou-row"><i></i><b></b><em></em></div>'
                '<div class="ou-row"><i></i><b></b></div>'
                '<div class="ou-row"><i></i><b></b><em></em></div></div></div>')
    return '<div class="shot"><div class="ui-hero"></div><div class="ui-row"><i></i><i></i><i></i><i></i></div></div>'


def page(lang):
    t = T[lang]
    nl_on, en_on = ("on", "") if lang == "nl" else ("", "on")
    nav = "".join(f'<a href="{h}">{x}</a>' for h, x in t["nav"])
    stats = "".join(
        f'<div class="stat reveal"><strong data-count="{n}" data-suffix="{s}">0{s}</strong><span>{x}</span></div>'
        for n, s, x in t["stats"])
    tick = "".join(f"<span>{x}</span>" for x in TICKER) * 2
    facts = "".join(f"<div>{ico(i)}{x}</div>" for i, x in t["facts"])
    focus = "".join(f'<div class="card reveal">{ico(i, "ico")}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["focus"])
    skills = "".join(
        f'<div class="card reveal">{ico(i, "ico")}<h3>{h[lang]}</h3><ul>{"".join(f"<li>{e(pick(x, lang))}</li>" for x in xs)}</ul></div>'
        for i, h, xs in SKILLS)
    def proj(p):
        btn = (f'<a class="btn btn-ghost btn-small" href="{p["url"]}" target="_blank" rel="noopener">{t["proj_btn"]} {ico("arrow")}</a>'
               if p.get("url") else "")
        note = f'<p class="note">{p["note"]}</p>' if p.get("note") else ""
        return f'''
        <article class="project{" project-wide" if p.get("wide") else ""} reveal">{shot(p)}
          <div class="project-body">
            <p class="tags">{p["tags"]}</p><h3>{p["title"]}</h3><p>{p["text"]}</p>
            <ul class="feat">{"".join(f"<li>{x}</li>" for x in p["feat"])}</ul>{note}
            {btn}
          </div>
        </article>'''
    projects = "".join(proj(p) for p in t["projects"])
    other = "".join(f'<div class="card reveal">{ico(i, "ico")}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["other_work"])
    amb = "".join(
        f'<div class="promise reveal">{ico(i, "ico")}<h3>{h}</h3><p>{p}</p><ul class="feat">{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>'
        for i, h, p, xs in t["amb"])
    interest = "".join(f"<span>{x}</span>" for x in t["interest"])
    ways = "".join(
        (f'<a class="way" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}>' if u else '<div class="way">')
        + f'{ico(i)}<div><small>{l}</small><span>{v}</span></div>' + ("</a>" if u else "</div>")
        for i, l, v, u in t["ways"])

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="theme-color" content="#03060e">
<meta property="og:type" content="profile">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="{URL}{t["file"] if lang == "en" else ""}">
<meta property="og:image" content="{URL}img/foto.jpg?v=2">
<meta property="og:locale" content="{t["locale"]}">
<link rel="alternate" hreflang="nl" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}index-en.html">
<link rel="icon" href="favicon.svg?v=2" type="image/svg+xml">
<link rel="icon" href="favicon-32.png?v=2" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@200;300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/cinema.css?v=2">
</head>
<body data-intro-sub="{t["intro_sub"]}">
<div class="grain" aria-hidden="true"></div>

<header class="nav">
  <div class="nav-inner">
    <a class="mono" href="#top" aria-label="Jochen Thoelen"><i>JT</i><b>Jochen Thoelen</b></a>
    <nav class="nav-links">{nav}</nav>
    <div class="lang"><a class="{nl_on}" href="index.html" hreflang="nl">NL</a><a class="{en_on}" href="index-en.html" hreflang="en">EN</a></div>
    <a class="btn btn-small" href="{PDF}" download>{ico("down")} {t["cv_btn"]}</a>
  </div>
</header>

<main id="top">
  <section class="hero">
    <canvas id="field" aria-hidden="true"></canvas>
    <div class="hero-vignette"></div>
    <div class="hero-content">
      <p class="eyebrow reveal"><span class="dot"></span>{t["eyebrow"]}</p>
      <h1><span class="line reveal">{t["h1"][0]}</span><span class="line reveal accent">{t["h1"][1]}</span></h1>
      <p class="hero-lead reveal">{t["lead"]}</p>
      <div class="hero-cta reveal">
        <a class="btn" href="{PDF}" download>{ico("down")} {t["cv_btn"]}</a>
        <a class="btn btn-ghost" href="#loopbaan">{t["cta2"]} {ico("arrow")}</a>
      </div>
    </div>
    <div class="scroll-cue" aria-hidden="true"><span></span></div>
  </section>

  <section class="intro">
    <div class="wrap">
      <p class="statement">{t["statement"]}</p>
      <div class="stats">{stats}</div>
    </div>
    <div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}</div></div>
  </section>

  <section class="section" id="over">
    <div class="wrap">
      <div class="about">
        <figure class="portrait reveal"><img src="img/foto.jpg?v=2" alt="Jochen Thoelen" width="800" height="1000" loading="lazy">
          <figcaption><b>{t["portrait_cap"][0]}</b>{t["portrait_cap"][1]}</figcaption></figure>
        <div class="about-text reveal">
          <p class="label">{t["about_label"]}</p>
          <h2>{t["about_h"]}</h2>
          {"".join(f"<p>{p}</p>" for p in t["about_p"])}
          <div class="facts">{facts}</div>
        </div>
      </div>
      <div class="cards">{focus}</div>
    </div>
  </section>

  <section class="section" id="loopbaan">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="label">{t["career_label"]}</p>
        <h2>{t["career_h"]}</h2>
        <p class="sub">{t["career_sub"]}</p>
      </div>
      <ol class="career">{career(lang, t)}
      </ol>
      <div class="pdf-cta reveal">
        <div><h3>{t["pdf_h"]}</h3><p>{t["pdf_p"]}</p></div>
        <a class="btn" href="{PDF}" download>{ico("down")} {t["pdf_btn"]}</a>
      </div>
    </div>
  </section>

  <section class="section" id="expertise">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="label">{t["skills_label"]}</p>
        <h2>{t["skills_h"]}</h2>
        <p class="sub">{t["skills_sub"]}</p>
      </div>
      <div class="cards three">{skills}</div>
    </div>
  </section>

  <section class="section" id="projecten">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="label">{t["proj_label"]}</p>
        <h2>{t["proj_h"]}</h2>
        <p class="sub">{t["proj_sub"]}</p>
      </div>
      <div class="projects">{projects}</div>
      <div class="cards three" style="margin-top:24px">{other}</div>
    </div>
  </section>

  <section class="section" id="ambities">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="label">{t["amb_label"]}</p>
        <h2>{t["amb_h"]}</h2>
        <p class="sub">{t["amb_sub"]}</p>
      </div>
      <div class="promise-grid">{amb}</div>
      <div class="interest reveal"><span class="label" style="border:0;background:none;padding:0">{t["interest_label"]}</span>{interest}</div>
    </div>
  </section>

  <section class="section contact" id="contact">
    <div class="contact-glow" aria-hidden="true"></div>
    <div class="wrap contact-inner">
      <div class="reveal">
        <p class="label">{t["contact_label"]}</p>
        <h2>{t["contact_h"]}</h2>
        <p class="sub">{t["contact_sub"]}</p>
        <div class="contact-ways">{ways}</div>
      </div>
      <form class="form reveal" id="contactForm" action="{FORMSPREE}" method="POST"
            data-wait="{t["f_wait"]}" data-ok="{t["f_ok"]}" data-err="{t["f_err"]}">
        <h3>{t["form_h"]}</h3>
        <div class="field"><label for="f-naam">{t["f_name"]}</label><input id="f-naam" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-mail">{t["f_mail"]}</label><input id="f-mail" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-onderwerp">{t["f_subj"]}</label><input id="f-onderwerp" name="subject" required></div>
        <div class="field"><label for="f-bericht">{t["f_msg"]}</label><textarea id="f-bericht" name="message" required></textarea></div>
        <button class="btn" type="submit">{t["f_send"]} {ico("arrow")}</button>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>
</main>

<footer class="footer">
  <div class="wrap footer-inner">
    <p>&copy; 2026 Jochen Thoelen</p>
    <p><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> &middot; <a href="mailto:{MAIL}">{MAIL}</a></p>
  </div>
</footer>

<script src="js/cinema.js" defer></script>
</body>
</html>
'''


if __name__ == "__main__":
    for lang in ("nl", "en"):
        path = os.path.join(SITE, T[lang]["file"])
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(page(lang))
        print("geschreven:", path)
