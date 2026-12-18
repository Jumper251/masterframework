from flask import Flask, request, redirect, url_for
from urllib.parse import urlparse, parse_qs
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////var/www/shortener.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
engine = create_engine(app.config["SQLALCHEMY_DATABASE_URI"])
Session = sessionmaker(bind=engine)

class URL:
    def __init__(self, id, short_url, dest_url):
        self.id = id
        self.short_url = short_url
        self.dest_url = dest_url

    def __repr__(self):
        return f"<URL('{self.id}', '{self.short_url}', '{self.dest_url}')"

class DB:
    def __init__(self):
        self.session = Session()

    def get_url(self, short_url):
        try:
            return self.session.query(URL).filter_by(short_url=short_url).one()
        except Exception as e:
            return None

    def add_url(self, short_url, dest_url):
        new_url = URL(None, short_url, dest_url)
        self.session.add(new_url)
        self.session.commit()

    def get_hit_count(self, short_url):
        try:
            url = self.get_url(short_url)
            if url:
                hit_count = self.session.query(self.session.query(Hit).filter_by(short_url=short_url).count())
                return hit_count
            else:
                return 0
        except Exception as e:
            return 0

    def update_hit_count(self, short_url):
        try:
            url = self.get_url(short_url)
            if url:
                hit_count = self.get_hit_count(short_url) + 1
                self.session.query(Hit).filter_by(short_url=short_url).update({"count": hit_count})
                self.session.commit()
        except Exception as e:
            self.session.rollback()

class Hit:
    def __init__(self, id, short_url, count):
        self.id = id
        self.short_url = short_url
        self.count = count

    def __repr__(self):
        return f"<Hit('{self.id}', '{self.short_url}', {self.count})"

def query_db(query, params):
    try:
        cur = Session()
        cur.execute(query, params)
        return cur.fetchall()
    except Exception as e:
        raise

def get_db():
    return DB()

def urlmatch(url):
    short = url.lower()
    match = query_db("SELECT dest FROM urls WHERE short =?", [short])
    if len(match) == 0:
        return "No match found"
    destination = match[0][0]
    srcip = request.remote_addr
    ip = ipaddress.ip_address(srcip)
    hittoday = query_db("SELECT * FROM hits WHERE short =? AND hitdate = date('now')", [short])
    hitfield = "hits%s" % (ip.version)
    if len(hittoday) == 0:
        get_db().add_url(short, destination)
    else:
        get_db().update_hit_count(short)
    return redirect(destination, code=302)
