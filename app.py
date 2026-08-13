from flask import Flask, render_template

app = Flask(__name__)

# --- Content -----------------------------------------------------------
# Edit the values below to update the site. No HTML/template editing needed
# for routine content changes.

PROFILE = {
    "name": "Stijn Nass",
    "handle": "nass@it",
    "title": "IT Consultant",
    "stack": ["Linux", "Azure", "Python", "Kubernetes"],
    "bio": (
        "Met meer dan een decennium aan ervaring in IT en Cloud Engineering "
        "ben ik gespecialiseerd in het ontwerpen, implementeren en beheren "
        "van innovatieve en schaalbare oplossingen. Mijn expertise omvat "
        "Linux, Kubernetes, Python, Azure en DevOps-tooling zoals Microsoft "
        "DevOps, Ansible en Git."
    ),
}

EXPERIENCE = [
    {
        "org": "InSpark",
        "desc": "Ontwikkeling van cloudoplossingen en Managed Services op Azure.",
    },
    {
        "org": "Universiteit Utrecht",
        "desc": "Automatisering van infrastructuren en optimalisatie van het cloudplatform.",
    },
    {
        "org": "Justitiële ICT Organisatie",
        "desc": "Implementatie van OpenShift-omgevingen en automatiseringsprocessen.",
    },
    {
        "org": "ASML",
        "desc": "Datacenter-migraties en inrichting van veilige Linux-infrastructuren.",
    },
]

SIDEPROJECTS = [
    {
        "name": "Dailystuffnow",
        "url": "https://dailystuffnow.com",
        "desc": "Sideproject met een dagelijkse selectie van interessante onderwerpen en ontdekkingen.",
    },
    {
        "name": "DailyProductNow",
        "url": "https://dailyproductnow.com",
        "desc": "Platform waarop ik producten en ideeen uitlicht die het ontdekken waard zijn.",
    },
    {
        "name": "Kindermopjes",
        "url": "https://kindermopjes.nl",
        "desc": "Nederlandse verzameling met kindvriendelijke mopjes voor thuis, school en onderweg.",
    },
        {
        "name": "Imkerswezep",
        "url": "https://imkerswezep.nl",
        "desc": "Website voor de Imkersvereninging Hattem-Wezep-Oldebroek",
    },
]

CERTIFICATIONS = [
    "Microsoft Certified: Azure Solutions Architect Expert",
    "Certified Kubernetes Administrator (CKA)",
    "Red Hat Certified Engineer (RHCE)",
    "Red Hat Certified Architect (RHCA)",
    "AWS Certified Solutions Architect – Associate",
    "Professional Scrum Master I",
]

CONTACT = {
    "email": "stijn@nassit.nl",
    "phone": "06-53531740",
    "linkedin": "https://www.linkedin.com/in/stijn-nass-577b6441/",
    "github": "https://github.com/StoneNLD",
}


@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=PROFILE,
        experience=EXPERIENCE,
        sideprojects=SIDEPROJECTS,
        certifications=CERTIFICATIONS,
        contact=CONTACT,
    )


if __name__ == "__main__":
    # For local development only. In production run with gunicorn, e.g.:
    #   gunicorn -w 2 -b 0.0.0.0:8000 app:app
    app.run(debug=True)
