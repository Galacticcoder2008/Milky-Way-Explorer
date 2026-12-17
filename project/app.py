import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

con = sqlite3.connect("facts.db")
db = con.cursor()

@app.route("/")
@app.route("/index.html")
def index():
    return render_template("index.html")

@app.route("/facts.html")
def facts():

    return render_template("facts.html")

@app.route("/trivia.html")
def trivia():
    return render_template("trivia.html")

''' ---- work in progress ---- '''

gal_obj = {'stars':[],'nebulae':[],'exoplanets':[],'dwarfplanets':[],'openclusters':[],'globularclusters':[],'others':[]}

for obj in gal_obj:
    rows = db.execute("SELECT * FROM " + obj)
    gal_obj[obj] = rows.fetchall()

imgs = {
    'stars': {
        'Sirius': 'static/sirius.jpg',
        'Betelgeuse': 'static/betelgeuse.jpg',
        'Proxima Centauri': 'static/proximacentauri.jpg',
        'Vega': 'static/vega.webp'
    },

    'nebulae': {
        'Orion Nebula': 'static/orion.jfif',
        'Eagle Nebula': 'static/eagle.webp',
        'Crab Nebula': 'static/crab.jfif',
        'Ring Nebula': 'static/ring.webp'
    },

    'exoplanets': {
        'Proxima Centauri b': 'static/proximacentaurib.jfif',
        'TRAPPIST-1e': 'static/trappist-1e.jfif',
        'Kepler-452b': 'static/Kepler-452b.jpg',
        '51 Pegasi b': 'static/51pegasi-b.jfif'
    },

    'openclusters': {
        'Pleiades': 'static/pleiades.jpg',
        'Hyades': 'static/hyades.jfif',
        'Beehive Cluster': 'static/beehive.jfif',
        'Double Cluster': 'static/double.jfif'
    },

    'globularclusters': {
        'Omega Centauri': 'static/omega centauri.jfif',
        'Messier 13': 'static/messier13.jfif',
        '47 Tucanae': 'static/47tucanae.jpg'
    },

    'dwarfplanets': {
        'Pluto': 'static/pluto.jfif',
        'Ceres': 'static/ceres.jfif',
        'Eris': 'static/eris.jfif',
        'Haumea': 'static/haumea.jfif'
    },

    'others': {
        'Sagittarius A*': 'static/sagittarius-A',
        'Cygnus X-1': 'static/cygnusx1.webp',
        'V404 Cygni': 'static/v404cygni.jfif',
        'Rho Ophiuchi Cloud Complex': 'static/rho ophiuchi.jfif'
    }
}


@app.route("/stars.html", methods = ["POST","GET"])
def stars():
    stars = gal_obj['stars']
    content = []
    distance = 0
    unit = ''
    img = ''
    star = ''
    if request.method == "POST":
        star = request.form.get("Stars")
        if star != None:
            for i in stars:
                if i[0]==star:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['stars'][star]
                    break
            return render_template("stars.html", name = "Stars", route_name = "/stars.html", collection = stars, facts = content, dist = distance, path = img, unit = unit, choice = star)
    return render_template("gallerylayout.html", name = "Stars", route_name = "/stars.html", collection = stars)

@app.route("/nebulae.html", methods = ["POST","GET"])
def nebulae():
    nebulae = gal_obj['nebulae']
    content = []
    distance = 0
    unit = ''
    img = ''
    nebula = ''
    if request.method == "POST":
        nebula = request.form.get("Nebulae")
        if nebula != None:
            for i in nebulae:
                if i[0]==nebula:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['nebulae'][nebula]
                    break
            return render_template("nebulae.html", name = "Nebulae", route_name = "/nebulae.html", collection = nebulae, facts = content, dist = distance, path = img, unit = unit, choice = nebula)
    return render_template("gallerylayout.html", name = "Nebulae", route_name = "/nebulae.html", collection = nebulae)

@app.route("/dwarfplanets.html", methods = ["POST","GET"])
def dwarfplanets():
    dwarfplanets = gal_obj['dwarfplanets']
    content = []
    distance = 0
    unit = ''
    img = ''
    planet = ''
    if request.method == "POST":
        planet = request.form.get("Dwarfplanets")
        if planet != None:
            for i in dwarfplanets:
                if i[0]==planet:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['dwarfplanets'][planet]
                    break
            return render_template("dwarfplanets.html", name = "Dwarfplanets", route_name = "/dwarfplanets.html", collection = dwarfplanets, facts = content, dist = distance, path = img, unit = unit, choice = planet)
    return render_template("gallerylayout.html", name = "Dwarfplanets", route_name = "/dwarfplanets.html", collection = dwarfplanets)

@app.route("/exoplanets.html", methods = ["POST","GET"])
def exoplanets():
    exoplanets = gal_obj['exoplanets']
    content = []
    distance = 0
    unit = ''
    img = ''
    planet = ''
    if request.method == "POST":
        planet = request.form.get("Exoplanets")
        if planet != None:
            for i in exoplanets:
                if i[0]==planet:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['exoplanets'][planet]
                    break
            return render_template("exoplanets.html", name = "Exoplanets", route_name = "/exoplanets.html", collection = exoplanets, facts = content, dist = distance, path = img, unit = unit, choice = planet)
    return render_template("gallerylayout.html", name = "Exoplanets", route_name = "/exoplanets.html", collection = exoplanets)

@app.route("/openclusters.html", methods = ["POST","GET"])
def openclusters():
    openclusters = gal_obj['openclusters']
    content = []
    distance = 0
    unit = ''
    img = ''
    cluster = ''
    if request.method == "POST":
        cluster = request.form.get("Openclusters")
        if cluster != None:
            for i in openclusters:
                if i[0]==cluster:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['openclusters'][cluster]
                    break
            return render_template("openclusters.html", name = "Openclusters", route_name = "/openclusters.html", collection = openclusters, facts = content, dist = distance, path = img, unit = unit, choice = cluster)
    return render_template("gallerylayout.html", name = "Openclusters", route_name = "/openclusters.html", collection = openclusters)

@app.route("/globularclusters.html", methods = ["POST","GET"])
def globularclusters():
    globularclusters = gal_obj['globularclusters']
    content = []
    distance = 0
    unit = ''
    img = ''
    cluster = ''
    if request.method == "POST":
        cluster = request.form.get("Globularclusters")
        if cluster != None:
            for i in globularclusters:
                if i[0]==cluster:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['globularclusters'][cluster]
                    break
            return render_template("globularclusters.html", name = "Globularclusters", route_name = "/globularclusters.html", collection = globularclusters, facts = content, dist = distance, path = img, unit = unit, choice = cluster)
    return render_template("gallerylayout.html", name = "Globularclusters", route_name = "/globularclusters.html", collection = globularclusters)

@app.route("/other.html", methods = ["POST","GET"])
def others():
    others = gal_obj['others']
    content = []
    distance = 0
    unit = ''
    img = ''
    obj = ''
    if request.method == "POST":
        obj = request.form.get("Others")
        if obj != None:
            for i in others:
                if i[0]==obj:
                    content = i[2].split('.')
                    distance = i[3]
                    unit = i[4]
                    img = imgs['others'][obj]
                    break
            return render_template("other.html", name = "Others", route_name = "/other.html", collection = others, facts = content, dist = distance, path = img, unit = unit, choice = obj)
    return render_template("gallerylayout.html", name = "Others", route_name = "/other.html", collection = others)
