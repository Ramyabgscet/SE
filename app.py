
from flask import Flask, render_template, redirect, url_for, session,g,abort,request
import sqlite3
from pathlib import Path
import os
import secrets
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

# SQLite database location
DATABASE = Path(app.instance_path) / "heritage.db"


# Connect to database
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(str(DATABASE))
        g.db.row_factory = sqlite3.Row

    return g.db


# Close database connection
@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()

# Secret key is used to manage sessions.
# Replace this with a private random key before deployment.
app.secret_key = "change-this-development-secret"

ADMIN_USERNAME = os.environ.get("KHC_ADMIN_USERNAME", "admin")

ADMIN_PASSWORD = os.environ.get("KHC_ADMIN_PASSWORD")

ADMIN_PASSWORD_HASH = (
    generate_password_hash(ADMIN_PASSWORD)
    if ADMIN_PASSWORD else None
)

# Website translations
translations = {
    "English": {
        "home": "Home",
        "heritage": "Heritage Sites",
        "temples": "Famous Temples",
        "dance": "Dance Forms",
        "festivals": "Festivals",
        "hero_title": "Discover the Heritage of Karnataka",
        "hero_desc": (
            "Explore ancient monuments, historic temples, "
            "traditional dance forms and vibrant festivals "
            "of Karnataka."
        ),
        "explore": "Explore Our Heritage",
        "heritage_desc": "Discover historical monuments and forts.",
        "temple_desc": "Explore ancient temples and architecture.",
        "dance_desc": "Experience Karnataka's traditional art forms.",
        "festival_desc": "Discover the celebrations and traditions.",
        "about": "About Our Project",
        "about_desc": (
            "Karnataka Heritage Connect is a digital platform "
            "dedicated to documenting, preserving and promoting "
            "the cultural heritage of Karnataka."
        ),
        "footer": "Preserving Karnataka's Heritage for Future Generations"
    },

    "Kannada": {
        "home": "ಮುಖಪುಟ",
        "heritage": "ಪಾರಂಪರಿಕ ತಾಣಗಳು",
        "temples": "ಪ್ರಸಿದ್ಧ ದೇವಾಲಯಗಳು",
        "dance": "ನೃತ್ಯ ಪ್ರಕಾರಗಳು",
        "festivals": "ಹಬ್ಬಗಳು",
        "hero_title": "ಕರ್ನಾಟಕದ ಪರಂಪರೆಯನ್ನು ಅನ್ವೇಷಿಸಿ",
        "hero_desc": (
            "ಕರ್ನಾಟಕದ ಪ್ರಾಚೀನ ಸ್ಮಾರಕಗಳು, ಐತಿಹಾಸಿಕ ದೇವಾಲಯಗಳು, "
            "ಸಾಂಪ್ರದಾಯಿಕ ನೃತ್ಯ ಪ್ರಕಾರಗಳು ಮತ್ತು ಹಬ್ಬಗಳನ್ನು "
            "ಅನ್ವೇಷಿಸಿ."
        ),
        "explore": "ನಮ್ಮ ಪರಂಪರೆಯನ್ನು ಅನ್ವೇಷಿಸಿ",
        "heritage_desc": "ಐತಿಹಾಸಿಕ ಸ್ಮಾರಕಗಳು ಮತ್ತು ಕೋಟೆಗಳನ್ನು ತಿಳಿಯಿರಿ.",
        "temple_desc": "ಪ್ರಾಚೀನ ದೇವಾಲಯಗಳು ಮತ್ತು ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "dance_desc": "ಕರ್ನಾಟಕದ ಸಾಂಪ್ರದಾಯಿಕ ಕಲಾ ಪ್ರಕಾರಗಳನ್ನು ತಿಳಿಯಿರಿ.",
        "festival_desc": "ಹಬ್ಬಗಳು ಮತ್ತು ಸಂಪ್ರದಾಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.",
        "about": "ನಮ್ಮ ಯೋಜನೆಯ ಬಗ್ಗೆ",
        "about_desc": (
            "ಕರ್ನಾಟಕ ಹೆರಿಟೇಜ್ ಕನೆಕ್ಟ್ ಕರ್ನಾಟಕದ ಸಾಂಸ್ಕೃತಿಕ "
            "ಪರಂಪರೆಯನ್ನು ದಾಖಲಿಸಲು, ಸಂರಕ್ಷಿಸಲು ಮತ್ತು "
            "ಪ್ರಚಾರ ಮಾಡಲು ಮೀಸಲಾದ ಡಿಜಿಟಲ್ ವೇದಿಕೆಯಾಗಿದೆ."
        ),
        "footer": "ಭವಿಷ್ಯದ ಪೀಳಿಗೆಗಾಗಿ ಕರ್ನಾಟಕದ ಪರಂಪರೆಯನ್ನು ಸಂರಕ್ಷಿಸೋಣ"
    }
}

# Homepage content
categories = [
    {
        "title_key": "heritage",
        "desc_key": "heritage_desc",
        "icon": "🏛️",
        "class": "heritage"
    },
    {
        "title_key": "temples",
        "desc_key": "temple_desc",
        "icon": "🛕",
        "class": "temples"
    },
    {
        "title_key": "dance",
        "desc_key": "dance_desc",
        "icon": "",
        "class": "dance"
    },
    {
        "title_key": "festivals",
        "desc_key": "festival_desc",
        "icon": "🎉",
        "class": "festivals"
    }
]

# Homepage
@app.route("/")
def home():
    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "index.html",
        text=text,
        categories=categories,
        language=language
    )



# Change website language
@app.route("/set-language/<language>")
def set_language(language):

    if language in translations:
        session["language"] = language

    return redirect(url_for("home"))


# Test database connection
@app.route("/db-test")
def db_test():

    if not DATABASE.exists():
        return {
            "status": "Database file not found",
            "expected_path": str(DATABASE)
        }, 404

    db = get_db()

    tables = db.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """).fetchall()

    return {
        "status": "Connected successfully!",
        "database_path": str(DATABASE),
        "tables": [row["name"] for row in tables]
    }


# Display heritage sites
@app.route("/heritage")
def heritage_sites():

    db = get_db()

    sites = db.execute("""
        SELECT * FROM heritage_sites
        ORDER BY id
    """).fetchall()

    language = session.get("language", "English")

    # Get translations for the selected language
    text = translations[language]

    return render_template(
        "heritage.html",
        sites=sites,
        language=language,
        text=text
    )



@app.route("/heritage/<slug>")
def heritage_detail(slug):

    db = get_db()

    site = db.execute(
        "SELECT * FROM heritage_sites WHERE slug = ?",
        (slug,)
    ).fetchone()

    if site is None:
        abort(404)

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "heritage_detail.html",
        site=site,
        language=language,
        text=text
    )


# Display all temples
@app.route("/temples")
def temples_page():
    db = get_db()

    temples = db.execute(
        "SELECT * FROM temples ORDER BY id"
    ).fetchall()

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "temples.html",
        temples=temples,
        language=language,
        text=text
    )


# Display individual temple details
@app.route("/temples/<slug>")
def temple_detail(slug):
    db = get_db()

    temple = db.execute(
        "SELECT * FROM temples WHERE slug = ?",
        (slug,)
    ).fetchone()

    if temple is None:
        abort(404)

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "temple_detail.html",
        temple=temple,
        language=language,
        text=text
    )



# Display all dance forms
@app.route("/dance")
def dance_page():
    db = get_db()

    dance_forms = db.execute(
        "SELECT * FROM dance_forms ORDER BY id"
    ).fetchall()

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "dance.html",
        dance_forms=dance_forms,
        language=language,
        text=text
    )


# Display individual dance form details
@app.route("/dance/<slug>")
def dance_detail(slug):
    db = get_db()

    dance = db.execute(
        "SELECT * FROM dance_forms WHERE slug = ?",
        (slug,)
    ).fetchone()

    if dance is None:
        abort(404)

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "dance_detail.html",
        dance=dance,
        language=language,
        text=text
    )



# Display all festivals
@app.route("/festivals")
def festivals_page():
    db = get_db()

    festivals = db.execute(
        "SELECT * FROM festivals ORDER BY id"
    ).fetchall()

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "festivals.html",
        festivals=festivals,
        language=language,
        text=text
    )


# Display individual festival details
@app.route("/festivals/<slug>")
def festival_detail(slug):
    db = get_db()

    festival = db.execute(
        "SELECT * FROM festivals WHERE slug = ?",
        (slug,)
    ).fetchone()

    if festival is None:
        abort(404)

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "festival_detail.html",
        festival=festival,
        language=language,
        text=text
    )


# Search and filter across all modules
@app.route("/search")
def search():
    db = get_db()

    query = request.args.get("q", "").strip()
    selected_category = request.args.get("category", "all")

    categories_to_search = {
        "heritage": {
            "table": "heritage_sites",
            "location_en": "district_en",
            "location_kn": "district_kn",
            "endpoint": "heritage_detail"
        },
        "temples": {
            "table": "temples",
            "location_en": "district_en",
            "location_kn": "district_kn",
            "endpoint": "temple_detail"
        },
        "dance": {
            "table": "dance_forms",
            "location_en": "region_en",
            "location_kn": "region_kn",
            "endpoint": "dance_detail"
        },
        "festivals": {
            "table": "festivals",
            "location_en": "region_en",
            "location_kn": "region_kn",
            "endpoint": "festival_detail"
        }
    }

    results = []

    if selected_category == "all":
        categories = categories_to_search
    elif selected_category in categories_to_search:
        categories = {
            selected_category: categories_to_search[selected_category]
        }
    else:
        categories = {}

    for category, info in categories.items():

        sql = f"""
            SELECT
                slug,
                name_en,
                name_kn,
                {info['location_en']} AS location_en,
                {info['location_kn']} AS location_kn,
                description_en,
                description_kn,
                image
            FROM {info['table']}
        """

        if query:
            sql += f"""
                WHERE name_en LIKE ?
                OR name_kn LIKE ?
                OR {info['location_en']} LIKE ?
                OR {info['location_kn']} LIKE ?
                OR description_en LIKE ?
                OR description_kn LIKE ?
            """

            keyword = f"%{query}%"
            rows = db.execute(
                sql,
                (keyword, keyword, keyword, keyword, keyword, keyword)
            ).fetchall()
        else:
            rows = db.execute(sql).fetchall()

        for row in rows:
            item = dict(row)
            item["endpoint"] = info["endpoint"]
            results.append(item)

    language = session.get("language", "English")
    text = translations[language]

    return render_template(
        "search.html",
        results=results,
        query=query,
        selected_category=selected_category,
        searched=bool(query) or selected_category != "all",
        language=language,
        text=text
    )



# Check whether the administrator is logged in
def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return view(*args, **kwargs)
    return wrapped_view


# Validate form token
def valid_csrf_token():
    return secrets.compare_digest(
        session.get("csrf_token", ""),
        request.form.get("csrf_token", "")
    )


# Admin login
@app.route("/admin", methods=["GET", "POST"])
def admin_login():

    if session.get("admin_logged_in"):
        return redirect(url_for("admin_dashboard"))

    session.setdefault("csrf_token", secrets.token_hex(32))
    error = None

    if request.method == "POST":

        if not valid_csrf_token():
            abort(400)

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (
            ADMIN_PASSWORD_HASH
            and username == ADMIN_USERNAME
            and check_password_hash(ADMIN_PASSWORD_HASH, password)
        ):
            session["admin_logged_in"] = True
            session["csrf_token"] = secrets.token_hex(32)
            return redirect(url_for("admin_dashboard"))

        error = "Invalid username or password."

    return render_template(
        "admin_login.html",
        error=error,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


# Admin dashboard
@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():

    db = get_db()

    counts = {
        "heritage": db.execute(
            "SELECT COUNT(*) FROM heritage_sites"
        ).fetchone()[0],

        "temples": db.execute(
            "SELECT COUNT(*) FROM temples"
        ).fetchone()[0],

        "dance": db.execute(
            "SELECT COUNT(*) FROM dance_forms"
        ).fetchone()[0],

        "festivals": db.execute(
            "SELECT COUNT(*) FROM festivals"
        ).fetchone()[0]
    }

    return render_template(
        "admin_dashboard.html",
        counts=counts,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


# Admin logout
@app.route("/admin/logout", methods=["POST"])
@admin_required
def admin_logout():

    if not valid_csrf_token():
        abort(400)

    session.pop("admin_logged_in", None)
    session.pop("csrf_token", None)

    return redirect(url_for("admin_login"))


@app.route("/admin/heritage")
@admin_required
def admin_heritage():
    db = get_db()

    sites = db.execute("""
        SELECT * FROM heritage_sites
        ORDER BY id
    """).fetchall()

    return render_template(
        "admin_heritage.html",
        sites=sites,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )




@app.route("/admin/heritage/add", methods=["GET", "POST"])
@admin_required
def admin_add_heritage():

    if request.method == "POST":

        if not valid_csrf_token():
            abort(400)

        slug = request.form.get("slug", "").strip()
        name_en = request.form.get("name_en", "").strip()
        name_kn = request.form.get("name_kn", "").strip()
        district_en = request.form.get("district_en", "").strip()
        district_kn = request.form.get("district_kn", "").strip()
        description_en = request.form.get("description_en", "").strip()
        description_kn = request.form.get("description_kn", "").strip()
        image = request.form.get("image", "").strip()

        if not slug or not name_en or not name_kn:
            abort(400, description="Slug and both names are required.")

        if image and ("/" in image or "\\" in image or ".." in image):
            abort(400, description="Enter only an image filename.")

        db = get_db()

        try:
            db.execute("""
                INSERT INTO heritage_sites
                (slug, name_en, name_kn, district_en, district_kn,
                 description_en, description_kn, image)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                slug, name_en, name_kn,
                district_en, district_kn,
                description_en, description_kn, image or None
            ))

            db.commit()

        except sqlite3.IntegrityError:
            abort(400, description="This slug already exists. Use another slug.")

        return redirect(url_for("admin_heritage"))

    return render_template(
        "admin_add_heritage.html",
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )



@app.route("/admin/heritage/edit/<int:site_id>",
           methods=["GET", "POST"])
@admin_required
def admin_edit_heritage(site_id):

    db = get_db()

    site = db.execute(
        "SELECT * FROM heritage_sites WHERE id = ?",
        (site_id,)
    ).fetchone()

    if site is None:
        abort(404)

    if request.method == "POST":

        if not valid_csrf_token():
            abort(400)

        slug = request.form.get("slug", "").strip()
        name_en = request.form.get("name_en", "").strip()
        name_kn = request.form.get("name_kn", "").strip()
        district_en = request.form.get("district_en", "").strip()
        district_kn = request.form.get("district_kn", "").strip()
        description_en = request.form.get("description_en", "").strip()
        description_kn = request.form.get("description_kn", "").strip()
        image = request.form.get("image", "").strip()

        if not slug or not name_en or not name_kn:
            abort(400, description="Required fields are missing.")

        if image and ("/" in image or "\\" in image or ".." in image):
            abort(400, description="Enter only an image filename.")

        try:
            db.execute("""
                UPDATE heritage_sites
                SET slug = ?,
                    name_en = ?,
                    name_kn = ?,
                    district_en = ?,
                    district_kn = ?,
                    description_en = ?,
                    description_kn = ?,
                    image = ?
                WHERE id = ?
            """, (
                slug, name_en, name_kn,
                district_en, district_kn,
                description_en, description_kn,
                image or None, site_id
            ))

            db.commit()

        except sqlite3.IntegrityError:
            abort(400, description="This slug is already in use.")

        return redirect(url_for("admin_heritage"))

    return render_template(
        "admin_edit_heritage.html",
        site=site,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )




@app.route("/admin/heritage/delete/<int:site_id>",
           methods=["POST"])
@admin_required
def admin_delete_heritage(site_id):

    if not valid_csrf_token():
        abort(400)

    db = get_db()

    db.execute(
        "DELETE FROM heritage_sites WHERE id = ?",
        (site_id,)
    )

    db.commit()

    return redirect(url_for("admin_heritage"))



# Common configuration for all four categories

ADMIN_TABLES = {
    "heritage": {
        "table": "heritage_sites",
        "location_en": "district_en",
        "location_kn": "district_kn",
        "label": "District"
    },
    "temples": {
        "table": "temples",
        "location_en": "district_en",
        "location_kn": "district_kn",
        "label": "District"
    },
    "dance": {
        "table": "dance_forms",
        "location_en": "region_en",
        "location_kn": "region_kn",
        "label": "Region"
    },
    "festivals": {
        "table": "festivals",
        "location_en": "region_en",
        "location_kn": "region_kn",
        "label": "Region"
    }
}


def get_admin_category(category):
    config = ADMIN_TABLES.get(category)

    if config is None:
        abort(404)

    return config


# Display records

@app.route("/admin/manage/<category>")
@admin_required
def admin_manage(category):

    config = get_admin_category(category)
    db = get_db()

    records = db.execute(
        f"""
        SELECT id, slug, name_en, name_kn,
               {config['location_en']} AS location_en,
               {config['location_kn']} AS location_kn,
               description_en, description_kn, image
        FROM {config['table']}
        ORDER BY id
        """
    ).fetchall()

    return render_template(
        "admin_manage.html",
        records=records,
        category=category,
        category_name=config["table"].replace("_", " ").title(),
        location_label=config["label"],
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


# Add a new record

@app.route("/admin/manage/<category>/add",
           methods=["GET", "POST"])
@admin_required
def admin_add_record(category):

    config = get_admin_category(category)
    db = get_db()

    if request.method == "POST":

        if not valid_csrf_token():
            abort(400)

        slug = request.form.get("slug", "").strip()
        name_en = request.form.get("name_en", "").strip()
        name_kn = request.form.get("name_kn", "").strip()
        location_en = request.form.get("location_en", "").strip()
        location_kn = request.form.get("location_kn", "").strip()
        description_en = request.form.get("description_en", "").strip()
        description_kn = request.form.get("description_kn", "").strip()
        image = request.form.get("image", "").strip()

        if not slug or not name_en or not name_kn:
            abort(400, description="Required fields are missing.")

        if image and (
            "/" in image or "\\" in image or ".." in image
        ):
            abort(400, description="Enter only an image filename.")

        try:
            db.execute(
                f"""
                INSERT INTO {config['table']}
                (slug, name_en, name_kn,
                 {config['location_en']},
                 {config['location_kn']},
                 description_en, description_kn, image)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    slug, name_en, name_kn,
                    location_en, location_kn,
                    description_en, description_kn,
                    image or None
                )
            )

            db.commit()

        except sqlite3.IntegrityError:
            abort(400, description="This slug already exists.")

        return redirect(
            url_for("admin_manage", category=category)
        )

    return render_template(
        "admin_record_form.html",
        page_title="Add New Record",
        category=category,
        location_label=config["label"],
        record=None,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


# Edit an existing record

@app.route("/admin/manage/<category>/edit/<int:record_id>",
           methods=["GET", "POST"])
@admin_required
def admin_edit_record(category, record_id):

    config = get_admin_category(category)
    db = get_db()

    record = db.execute(
        f"""
        SELECT id, slug, name_en, name_kn,
               {config['location_en']} AS location_en,
               {config['location_kn']} AS location_kn,
               description_en, description_kn, image
        FROM {config['table']}
        WHERE id = ?
        """,
        (record_id,)
    ).fetchone()

    if record is None:
        abort(404)

    if request.method == "POST":

        if not valid_csrf_token():
            abort(400)

        slug = request.form.get("slug", "").strip()
        name_en = request.form.get("name_en", "").strip()
        name_kn = request.form.get("name_kn", "").strip()
        location_en = request.form.get("location_en", "").strip()
        location_kn = request.form.get("location_kn", "").strip()
        description_en = request.form.get("description_en", "").strip()
        description_kn = request.form.get("description_kn", "").strip()
        image = request.form.get("image", "").strip()

        if not slug or not name_en or not name_kn:
            abort(400, description="Required fields are missing.")

        if image and (
            "/" in image or "\\" in image or ".." in image
        ):
            abort(400, description="Enter only an image filename.")

        try:
            db.execute(
                f"""
                UPDATE {config['table']}
                SET slug = ?,
                    name_en = ?,
                    name_kn = ?,
                    {config['location_en']} = ?,
                    {config['location_kn']} = ?,
                    description_en = ?,
                    description_kn = ?,
                    image = ?
                WHERE id = ?
                """,
                (
                    slug, name_en, name_kn,
                    location_en, location_kn,
                    description_en, description_kn,
                    image or None, record_id
                )
            )

            db.commit()

        except sqlite3.IntegrityError:
            abort(400, description="This slug is already in use.")

        return redirect(
            url_for("admin_manage", category=category)
        )

    return render_template(
        "admin_record_form.html",
        page_title="Edit Record",
        category=category,
        location_label=config["label"],
        record=record,
        csrf_token=session["csrf_token"],
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


# Delete a record

@app.route("/admin/manage/<category>/delete/<int:record_id>",
           methods=["POST"])
@admin_required
def admin_delete_record(category, record_id):

    if not valid_csrf_token():
        abort(400)

    config = get_admin_category(category)
    db = get_db()

    db.execute(
        f"DELETE FROM {config['table']} WHERE id = ?",
        (record_id,)
    )

    db.commit()

    return redirect(
        url_for("admin_manage", category=category)
    )



@app.route("/map")
def map_page():

    db = get_db()

    map_tables = [
        {
            "table": "heritage_sites",
            "category": "heritage",
            "category_name": "Heritage Site",
            "location_column": "district_en",
            "endpoint": "heritage_detail"
        },
        {
            "table": "temples",
            "category": "temples",
            "category_name": "Temple",
            "location_column": "district_en",
            "endpoint": "temple_detail"
        },
        {
            "table": "dance_forms",
            "category": "dance",
            "category_name": "Dance Form",
            "location_column": "region_en",
            "endpoint": "dance_detail"
        },
        {
            "table": "festivals",
            "category": "festivals",
            "category_name": "Festival",
            "location_column": "region_en",
            "endpoint": "festival_detail"
        }
    ]

    locations = []

    for item in map_tables:

        records = db.execute(f"""
            SELECT slug, name_en,
                   {item['location_column']} AS location,
                   latitude, longitude
            FROM {item['table']}
            WHERE latitude IS NOT NULL
              AND longitude IS NOT NULL
        """).fetchall()

        for record in records:

            locations.append({
                "name": record["name_en"],
                "location": record["location"] or "",
                "latitude": record["latitude"],
                "longitude": record["longitude"],
                "category": item["category"],
                "category_name": item["category_name"],
                "url": url_for(
                    item["endpoint"],
                    slug=record["slug"]
                )
            })

    return render_template(
        "map.html",
        locations=locations,
        language=session.get("language", "English"),
        text=translations[session.get("language", "English")]
    )


if __name__ == "__main__":
    app.run(debug=True)


